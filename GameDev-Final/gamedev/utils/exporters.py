"""
utils/exporters.py
Exportación a Excel (openpyxl) y PDF (reportlab).
Incluye filtros por fechas y categorías.
"""
import os
from datetime import datetime
from tkinter import messagebox, filedialog, ttk
import tkinter as tk

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    EXCEL_OK = True
except ImportError:
    EXCEL_OK = False

try:
    from reportlab.lib.pagesizes import A4, letter
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle,
                                    Paragraph, Spacer, HRFlowable)
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    PDF_OK = True
except ImportError:
    PDF_OK = False


# ─────────────────────────────────────────────────────────────
#  EXPORTAR A EXCEL
# ─────────────────────────────────────────────────────────────
def exportar_excel(columns, rows, titulo="GameDev Export",
                   parent=None, filtros=None):
    """
    Exporta datos a Excel con formato profesional.
    filtros: dict opcional {'fecha_desde': str, 'fecha_hasta': str, 'categoria': str}
    """
    if not EXCEL_OK:
        messagebox.showerror("Librería faltante",
            "openpyxl no está instalado.\nEjecuta: pip install openpyxl")
        return

    # ── Aplicar filtros ──────────────────────────────────────
    rows_filtradas = _aplicar_filtros(columns, rows, filtros)
    if not rows_filtradas:
        messagebox.showwarning("Sin datos", "No hay datos que coincidan con los filtros.")
        return

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_default = f"gamedev_{titulo.lower().replace(' ', '_')}_{ts}.xlsx"
    filepath = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Excel", "*.xlsx"), ("Todos", "*.*")],
        initialfile=nombre_default,
        title="Guardar Excel",
        parent=parent
    )
    if not filepath:
        return

    try:
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = titulo[:31]  # max 31 chars

        # ── Estilos ──────────────────────────────────────────
        thin = Side(style="thin", color="CCCCCC")
        border = Border(left=thin, right=thin, top=thin, bottom=thin)

        hdr_font  = Font(bold=True, color="FFFFFF", size=11, name="Calibri")
        hdr_fill  = PatternFill("solid", fgColor="1a237e")
        hdr_align = Alignment(horizontal="center", vertical="center", wrap_text=True)

        title_font = Font(bold=True, color="1a237e", size=14, name="Calibri")
        meta_font  = Font(italic=True, color="757575", size=9)

        # ── Título del reporte ───────────────────────────────
        ws.merge_cells(start_row=1, start_column=1,
                       end_row=1, end_column=len(columns))
        title_cell = ws.cell(row=1, column=1, value=f"🎮 {titulo}")
        title_cell.font = title_font
        title_cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[1].height = 30

        # ── Metadata ─────────────────────────────────────────
        ws.merge_cells(start_row=2, start_column=1,
                       end_row=2, end_column=len(columns))
        meta = f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')} | Registros: {len(rows_filtradas)}"
        if filtros:
            partes = []
            if filtros.get("fecha_desde"): partes.append(f"Desde: {filtros['fecha_desde']}")
            if filtros.get("fecha_hasta"): partes.append(f"Hasta: {filtros['fecha_hasta']}")
            if filtros.get("categoria"):   partes.append(f"Categoría: {filtros['categoria']}")
            if partes: meta += " | Filtros: " + " | ".join(partes)
        meta_cell = ws.cell(row=2, column=1, value=meta)
        meta_cell.font = meta_font
        meta_cell.alignment = Alignment(horizontal="center")
        ws.row_dimensions[2].height = 18

        # ── Fila vacía de separación ─────────────────────────
        ws.row_dimensions[3].height = 6

        # ── Encabezados ──────────────────────────────────────
        for col_i, col_name in enumerate(columns, start=1):
            cell = ws.cell(row=4, column=col_i, value=str(col_name).upper())
            cell.font      = hdr_font
            cell.fill      = hdr_fill
            cell.alignment = hdr_align
            cell.border    = border
        ws.row_dimensions[4].height = 22

        # ── Datos ────────────────────────────────────────────
        fill_par  = PatternFill("solid", fgColor="E8EAF6")
        fill_impar = PatternFill("solid", fgColor="FFFFFF")

        for row_i, row_data in enumerate(rows_filtradas, start=5):
            fill = fill_par if row_i % 2 == 0 else fill_impar
            for col_i, value in enumerate(row_data, start=1):
                cell = ws.cell(row=row_i, column=col_i,
                               value=str(value) if value is not None else "")
                cell.fill      = fill
                cell.border    = border
                cell.alignment = Alignment(horizontal="left", vertical="center",
                                           wrap_text=False)

        # ── Ajustar anchos ───────────────────────────────────
        for col in ws.columns:
            col_letter = get_column_letter(col[0].column)
            max_len = 10
            for cell in col:
                try:
                    if cell.value:
                        max_len = max(max_len, len(str(cell.value)))
                except Exception:
                    pass
            ws.column_dimensions[col_letter].width = min(max_len + 4, 45)

        # ── Autofilter & Freeze ──────────────────────────────
        ws.auto_filter.ref = ws.dimensions
        ws.freeze_panes = "A5"

        wb.save(filepath)
        messagebox.showinfo("✅ Exportación exitosa",
            f"Archivo guardado:\n{filepath}\n\n{len(rows_filtradas)} registros exportados.")

    except Exception as e:
        messagebox.showerror("Error al exportar", f"No se pudo guardar:\n{e}")


# ─────────────────────────────────────────────────────────────
#  EXPORTAR A PDF
# ─────────────────────────────────────────────────────────────
def exportar_pdf(columns, rows, titulo="GameDev Report",
                 parent=None, filtros=None):
    """
    Exporta datos a PDF con formato profesional usando reportlab.
    """
    if not PDF_OK:
        messagebox.showerror("Librería faltante",
            "reportlab no está instalado.\nEjecuta: pip install reportlab")
        return

    rows_filtradas = _aplicar_filtros(columns, rows, filtros)
    if not rows_filtradas:
        messagebox.showwarning("Sin datos", "No hay datos que coincidan con los filtros.")
        return

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_default = f"gamedev_{titulo.lower().replace(' ', '_')}_{ts}.pdf"
    filepath = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF", "*.pdf"), ("Todos", "*.*")],
        initialfile=nombre_default,
        title="Guardar PDF",
        parent=parent
    )
    if not filepath:
        return

    try:
        doc = SimpleDocTemplate(
            filepath, pagesize=A4,
            rightMargin=1.5*cm, leftMargin=1.5*cm,
            topMargin=2*cm, bottomMargin=2*cm
        )

        styles = getSampleStyleSheet()
        story  = []

        # ── Título ───────────────────────────────────────────
        style_title = ParagraphStyle(
            "ReportTitle", parent=styles["Heading1"],
            fontSize=18, textColor=colors.HexColor("#1a237e"),
            spaceAfter=4, alignment=TA_CENTER
        )
        story.append(Paragraph(f"🎮 {titulo}", style_title))

        # ── Fecha e info ─────────────────────────────────────
        style_meta = ParagraphStyle(
            "Meta", parent=styles["Normal"],
            fontSize=8, textColor=colors.grey,
            alignment=TA_CENTER, spaceAfter=12
        )
        meta = f"Generado el {datetime.now().strftime('%d/%m/%Y a las %H:%M')} · {len(rows_filtradas)} registros"
        if filtros:
            partes = []
            if filtros.get("fecha_desde"): partes.append(f"Desde: {filtros['fecha_desde']}")
            if filtros.get("fecha_hasta"): partes.append(f"Hasta: {filtros['fecha_hasta']}")
            if filtros.get("categoria"):   partes.append(f"Categoría: {filtros['categoria']}")
            if partes: meta += " · Filtros: " + " | ".join(partes)
        story.append(Paragraph(meta, style_meta))
        story.append(HRFlowable(width="100%", thickness=1,
                                color=colors.HexColor("#1a237e")))
        story.append(Spacer(1, 0.4*cm))

        # ── Tabla ────────────────────────────────────────────
        header_row  = [str(c).upper() for c in columns]
        table_data  = [header_row] + [
            [str(v)[:40] if v is not None else "" for v in row]
            for row in rows_filtradas
        ]

        # Calcular anchos de columna proporcionales
        page_w = A4[0] - 3*cm
        n_cols = len(columns)
        col_w  = [page_w / n_cols] * n_cols

        table = Table(table_data, colWidths=col_w, repeatRows=1)

        # Estilos de la tabla
        ts_style = TableStyle([
            # Encabezado
            ("BACKGROUND",    (0, 0), (-1, 0),  colors.HexColor("#1a237e")),
            ("TEXTCOLOR",     (0, 0), (-1, 0),  colors.white),
            ("FONTNAME",      (0, 0), (-1, 0),  "Helvetica-Bold"),
            ("FONTSIZE",      (0, 0), (-1, 0),  8),
            ("ALIGN",         (0, 0), (-1, 0),  "CENTER"),
            ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING",    (0, 0), (-1, 0),  6),
            ("BOTTOMPADDING", (0, 0), (-1, 0),  6),
            # Filas pares/impares
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.HexColor("#E8EAF6"), colors.white]),
            # Datos
            ("FONTNAME",      (0, 1), (-1, -1), "Helvetica"),
            ("FONTSIZE",      (0, 1), (-1, -1), 7),
            ("TOPPADDING",    (0, 1), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 1), (-1, -1), 4),
            # Bordes
            ("GRID",          (0, 0), (-1, -1), 0.4, colors.HexColor("#CCCCCC")),
            ("LINEBELOW",     (0, 0), (-1, 0),  1.2, colors.HexColor("#1a237e")),
        ])
        table.setStyle(ts_style)
        story.append(table)

        # ── Pie de página ─────────────────────────────────────
        story.append(Spacer(1, 0.5*cm))
        story.append(HRFlowable(width="100%", thickness=0.5,
                                color=colors.grey))
        style_footer = ParagraphStyle(
            "Footer", parent=styles["Normal"],
            fontSize=7, textColor=colors.grey, alignment=TA_CENTER
        )
        story.append(Paragraph("GameDev Management System · Documento generado automáticamente",
                               style_footer))

        doc.build(story)
        messagebox.showinfo("✅ PDF generado",
            f"Archivo guardado:\n{filepath}\n\n{len(rows_filtradas)} registros exportados.")

    except Exception as e:
        messagebox.showerror("Error al generar PDF", f"No se pudo crear el PDF:\n{e}")


# ─────────────────────────────────────────────────────────────
#  DIÁLOGO DE FILTROS DE EXPORTACIÓN
# ─────────────────────────────────────────────────────────────
def dialogo_filtros(parent, columns, rows, titulo="Exportar"):
    """
    Abre un diálogo para configurar filtros antes de exportar.
    Retorna (formato, filtros) o (None, None) si se cancela.
    """
    result = {"formato": None, "filtros": None}

    win = tk.Toplevel(parent)
    win.title(f"Filtros de exportación — {titulo}")
    win.geometry("420x380")
    win.resizable(False, False)
    win.grab_set()

    try:
        from tkcalendar import DateEntry
        CALENDAR_OK = True
    except ImportError:
        CALENDAR_OK = False

    ttk.Label(win, text=f"Configurar exportación: {titulo}",
              font=("Segoe UI", 11, "bold")).pack(pady=(15, 5))

    frm = ttk.LabelFrame(win, text="Filtros (opcionales)", padding=10)
    frm.pack(fill=tk.X, padx=15, pady=5)

    # Detectar columnas de fecha
    date_cols = [c for c in columns if "fecha" in str(c).lower()]

    ttk.Label(frm, text="Columna de fecha:").grid(row=0, column=0, sticky="w", pady=4)
    combo_col = ttk.Combobox(frm, values=["(ninguna)"] + date_cols, width=20, state="readonly")
    combo_col.set("(ninguna)")
    combo_col.grid(row=0, column=1, sticky="w", padx=5, pady=4)

    ttk.Label(frm, text="Fecha desde:").grid(row=1, column=0, sticky="w", pady=4)
    if CALENDAR_OK:
        entry_desde = DateEntry(frm, width=18, date_pattern="yyyy-mm-dd")
    else:
        entry_desde = ttk.Entry(frm, width=20)
    entry_desde.grid(row=1, column=1, sticky="w", padx=5)

    ttk.Label(frm, text="Fecha hasta:").grid(row=2, column=0, sticky="w", pady=4)
    if CALENDAR_OK:
        entry_hasta = DateEntry(frm, width=18, date_pattern="yyyy-mm-dd")
    else:
        entry_hasta = ttk.Entry(frm, width=20)
    entry_hasta.grid(row=2, column=1, sticky="w", padx=5)

    # Filtro por categoría (si hay columnas tipo ENUM/texto)
    text_cols = [c for c in columns if "estado" in str(c).lower()
                 or "tipo" in str(c).lower()
                 or "genero" in str(c).lower()
                 or "especialidad" in str(c).lower()]
    ttk.Label(frm, text="Filtrar por estado/tipo:").grid(row=3, column=0, sticky="w", pady=4)
    unique_vals = []
    if text_cols:
        col_idx = columns.index(text_cols[0]) if text_cols[0] in columns else -1
        if col_idx >= 0:
            unique_vals = list(set(str(r[col_idx]) for r in rows if r[col_idx]))
    combo_cat = ttk.Combobox(frm, values=["(todos)"] + sorted(unique_vals),
                             width=20, state="readonly")
    combo_cat.set("(todos)")
    combo_cat.grid(row=3, column=1, sticky="w", padx=5, pady=4)

    # Formato
    frm2 = ttk.LabelFrame(win, text="Formato de exportación", padding=10)
    frm2.pack(fill=tk.X, padx=15, pady=5)
    fmt_var = tk.StringVar(value="excel")
    ttk.Radiobutton(frm2, text="📊 Excel (.xlsx)", variable=fmt_var, value="excel").pack(side=tk.LEFT, padx=15)
    ttk.Radiobutton(frm2, text="📄 PDF (.pdf)",    variable=fmt_var, value="pdf").pack(side=tk.LEFT, padx=15)

    def on_exportar():
        fecha_col = combo_col.get()
        if fecha_col == "(ninguna)": fecha_col = None
        desde = entry_desde.get() if CALENDAR_OK else entry_desde.get().strip()
        hasta = entry_hasta.get() if CALENDAR_OK else entry_hasta.get().strip()
        cat   = combo_cat.get() if combo_cat.get() != "(todos)" else None
        result["formato"] = fmt_var.get()
        result["filtros"] = {
            "fecha_col":   fecha_col,
            "fecha_desde": desde or None,
            "fecha_hasta": hasta or None,
            "categoria":   cat,
            "cat_cols":    text_cols
        }
        win.destroy()

    def on_cancelar():
        win.destroy()

    btn_f = ttk.Frame(win)
    btn_f.pack(pady=10)
    ttk.Button(btn_f, text="📤 Exportar", command=on_exportar).pack(side=tk.LEFT, padx=8)
    ttk.Button(btn_f, text="❌ Cancelar", command=on_cancelar).pack(side=tk.LEFT, padx=8)

    win.wait_window()
    return result["formato"], result["filtros"]


# ─────────────────────────────────────────────────────────────
#  HELPERS INTERNOS
# ─────────────────────────────────────────────────────────────
def _aplicar_filtros(columns, rows, filtros):
    """Filtra las filas según los criterios del diccionario filtros."""
    if not filtros:
        return list(rows)

    resultado = list(rows)

    fecha_col  = filtros.get("fecha_col")
    desde      = filtros.get("fecha_desde")
    hasta      = filtros.get("fecha_hasta")
    cat        = filtros.get("categoria")
    cat_cols   = filtros.get("cat_cols", [])

    # Índice de columna de fecha
    if fecha_col and fecha_col in columns:
        fi = list(columns).index(fecha_col)
        if desde:
            resultado = [r for r in resultado
                         if r[fi] and str(r[fi]) >= str(desde)]
        if hasta:
            resultado = [r for r in resultado
                         if r[fi] and str(r[fi]) <= str(hasta)]

    # Filtro por categoría
    if cat and cat_cols:
        for cc in cat_cols:
            if cc in columns:
                ci = list(columns).index(cc)
                resultado = [r for r in resultado if str(r[ci]) == cat]
                break

    return resultado
