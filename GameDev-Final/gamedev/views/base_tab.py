"""
views/base_tab.py
Clase base para todas las pestañas/vistas.
Proporciona Treeview, búsqueda, botones CRUD, exportación y helpers de formulario.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from config.settings import ICONS
from utils.exporters import dialogo_filtros, exportar_excel, exportar_pdf
from utils.validators import confirmar_operacion


class BaseTab(ttk.Frame):
    """
    Clase base MVC-POO para cada pestaña de la aplicación.
    Implementa la vista con Treeview, formulario y botones CRUD.
    Las subclases implementan los métodos abstractos.
    """

    TAB_TITLE = "Base"

    def __init__(self, parent, db, theme_manager=None):
        super().__init__(parent)
        self.db    = db
        self.theme = theme_manager
        self._build()

    # ── Construcción del layout ──────────────────────────────
    def _build(self):
        # ── Panel izquierdo: formulario ──────────────────────
        self.form_frame = ttk.LabelFrame(self, text=f"  {ICONS['settings']} Formulario",
                                         padding=(12, 8))
        self.form_frame.pack(side=tk.LEFT, fill=tk.Y,
                             padx=(8, 4), pady=8)

        # ── Panel derecho ────────────────────────────────────
        right = ttk.Frame(self)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True,
                   padx=(4, 8), pady=8)

        # ── Barra de búsqueda ────────────────────────────────
        bar = ttk.Frame(right)
        bar.pack(fill=tk.X, pady=(0, 6))

        ttk.Label(bar, text=f"{ICONS['search']} Buscar:").pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        se = ttk.Entry(bar, textvariable=self.search_var, width=28)
        se.pack(side=tk.LEFT, padx=4)
        se.bind("<Return>", lambda e: self._search())

        ttk.Button(bar, text=f"{ICONS['search']} Buscar",
                   command=self._search).pack(side=tk.LEFT, padx=2)
        ttk.Button(bar, text=f"{ICONS['refresh']} Todos",
                   command=self._show_all).pack(side=tk.LEFT, padx=2)

        # ── Treeview ─────────────────────────────────────────
        tf = ttk.Frame(right)
        tf.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(tf, show="headings", selectmode="browse")
        vsb = ttk.Scrollbar(tf, orient="vertical",   command=self.tree.yview)
        hsb = ttk.Scrollbar(tf, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        vsb.pack(side=tk.RIGHT,  fill=tk.Y)
        hsb.pack(side=tk.BOTTOM, fill=tk.X)
        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)
        # Colores alternados en filas
        self.tree.tag_configure("par",   background="#E8EAF6")
        self.tree.tag_configure("impar", background="#FFFFFF")

        # ── Botones CRUD + Exportar ───────────────────────────
        bf = ttk.Frame(right)
        bf.pack(fill=tk.X, pady=(6, 0))

        btn_data = [
            (f"{ICONS['save']}  Guardar",        "Success.TButton", self._insert),
            (f"{ICONS['update']}  Actualizar",   "TButton",         self._update),
            (f"{ICONS['delete']}  Eliminar",     "Danger.TButton",  self._delete),
            (f"{ICONS['clear']}  Limpiar",       "Warning.TButton", self._clear),
            (f"{ICONS['excel']}  Excel",         "TButton",         self._export_dialog),
            (f"{ICONS['pdf']}  PDF",             "TButton",         self._export_pdf_dialog),
        ]
        for text, style, cmd in btn_data:
            ttk.Button(bf, text=text, style=style,
                       command=cmd).pack(side=tk.LEFT, padx=2)

        # Construir formulario específico
        self._build_form()
        self._show_all()

    # ── Exportación con diálogo de filtros ───────────────────
    def _export_dialog(self):
        cols = self.tree["columns"]
        rows = [self.tree.item(i)["values"] for i in self.tree.get_children()]
        if not rows:
            messagebox.showwarning("Sin datos", "No hay datos para exportar.")
            return
        fmt, filtros = dialogo_filtros(self, list(cols), rows, self.TAB_TITLE)
        if fmt == "excel":
            exportar_excel(list(cols), rows, self.TAB_TITLE, self, filtros)
        elif fmt == "pdf":
            exportar_pdf(list(cols), rows, self.TAB_TITLE, self, filtros)

    def _export_pdf_dialog(self):
        cols = self.tree["columns"]
        rows = [self.tree.item(i)["values"] for i in self.tree.get_children()]
        if not rows:
            messagebox.showwarning("Sin datos", "No hay datos para exportar.")
            return
        exportar_pdf(list(cols), rows, self.TAB_TITLE, self)

    # ── Helpers de formulario ────────────────────────────────
    def _lbl_entry(self, label, row, width=26, state="normal"):
        ttk.Label(self.form_frame, text=label).grid(
            row=row, column=0, sticky=tk.W, pady=3, padx=(0, 8))
        e = ttk.Entry(self.form_frame, width=width, state=state)
        e.grid(row=row, column=1, sticky=tk.W, pady=3)
        return e

    def _lbl_entry_numeric(self, label, row, width=26):
        """Entry que solo acepta números."""
        ttk.Label(self.form_frame, text=label).grid(
            row=row, column=0, sticky=tk.W, pady=3, padx=(0, 8))
        vcmd = (self.winfo_toplevel().register(self._solo_numeros), "%P")
        e = ttk.Entry(self.form_frame, width=width,
                      validate="key", validatecommand=vcmd)
        e.grid(row=row, column=1, sticky=tk.W, pady=3)
        return e

    @staticmethod
    def _solo_numeros(P):
        """Valida que solo se ingresen números (enteros o decimales)."""
        if P == "":
            return True
        try:
            float(P)
            return True
        except ValueError:
            return False

    def _lbl_combo(self, label, row, values, width=23):
        ttk.Label(self.form_frame, text=label).grid(
            row=row, column=0, sticky=tk.W, pady=3, padx=(0, 8))
        c = ttk.Combobox(self.form_frame, values=values,
                         width=width, state="readonly")
        c.grid(row=row, column=1, sticky=tk.W, pady=3)
        return c

    def _lbl_date(self, label, row):
        ttk.Label(self.form_frame, text=f"{ICONS['calendar']} {label}").grid(
            row=row, column=0, sticky=tk.W, pady=3, padx=(0, 8))
        d = DateEntry(self.form_frame, width=22, background="darkblue",
                      foreground="white", borderwidth=2,
                      date_pattern="yyyy-mm-dd")
        d.grid(row=row, column=1, sticky=tk.W, pady=3)
        return d

    def _set_entry(self, widget, value):
        if isinstance(widget, DateEntry):
            try:
                if value:
                    widget.set_date(str(value))
            except Exception:
                pass
        elif isinstance(widget, ttk.Combobox):
            widget.set(str(value) if value else "")
        else:
            widget.config(state="normal")
            widget.delete(0, tk.END)
            widget.insert(0, str(value) if value is not None else "")

    def _get(self, widget):
        if isinstance(widget, DateEntry):
            return widget.get_date().strftime("%Y-%m-%d")
        v = widget.get().strip()
        return v if v else None

    # ── Treeview helpers ─────────────────────────────────────
    def _populate_tree(self, results):
        self.tree.delete(*self.tree.get_children())
        if not results:
            return
        headers, rows = results[0]
        self.tree["columns"] = headers
        for col in headers:
            self.tree.heading(col, text=col,
                              command=lambda c=col: self._sort_tree(c, False))
            self.tree.column(col, width=130, minwidth=60, stretch=True)
        for i, row in enumerate(rows):
            tag = "par" if i % 2 == 0 else "impar"
            self.tree.insert("", tk.END, values=row, tags=(tag,))

    def _sort_tree(self, col, reverse):
        """Ordena el Treeview al hacer clic en el encabezado."""
        data = [(self.tree.set(child, col), child)
                for child in self.tree.get_children("")]
        data.sort(reverse=reverse)
        for idx, (_, child) in enumerate(data):
            self.tree.move(child, "", idx)
            tag = "par" if idx % 2 == 0 else "impar"
            self.tree.item(child, tags=(tag,))
        self.tree.heading(col,
            command=lambda: self._sort_tree(col, not reverse))

    def _on_select(self, event):
        sel = self.tree.selection()
        if sel:
            self._fill_form(self.tree.item(sel[0])["values"])

    # ── Métodos abstractos (las subclases DEBEN implementar) ─
    def _build_form(self):   raise NotImplementedError
    def _get_form_values(self): raise NotImplementedError
    def _fill_form(self, values): raise NotImplementedError
    def _clear(self):        raise NotImplementedError
    def _insert(self):       raise NotImplementedError
    def _update(self):       raise NotImplementedError
    def _delete(self):       raise NotImplementedError
    def _show_all(self):     raise NotImplementedError
    def _search(self):       raise NotImplementedError
