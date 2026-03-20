"""
views/tarea_tab.py  /  views/asset_tab.py
Vistas para Tareas de Desarrollo y Assets Gráficos.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from views.base_tab import BaseTab
from models import TareaModel, TareaRepository, AssetGraficoModel, AssetGraficoRepository
from utils.validators import (validar_requerido, validar_numerico,
                               validar_longitud, confirmar_operacion)
from utils.image_handler import (seleccionar_imagen, validar_imagen,
                                 cargar_thumbnail, PILLOW_OK)
from config.settings import ICONS


# ─────────────────────────────────────────────────────────────
#  TAB 3 — TAREAS DE DESARROLLO
# ─────────────────────────────────────────────────────────────
class TareaTab(BaseTab):

    TAB_TITLE = "Tareas de Desarrollo"

    def __init__(self, parent, db, theme_manager=None):
        self._repo = TareaRepository(db)
        super().__init__(parent, db, theme_manager)

    def _build_form(self):
        self.e_codigo      = self._lbl_entry("Código Tarea *:",      0)
        self.e_videojuego  = self._lbl_entry("Código Videojuego *:", 1)
        self.e_modulo      = self._lbl_combo("Módulo *:", 2, TareaModel.MODULOS)
        self.e_descripcion = self._lbl_entry("Descripción *:",       3, width=30)
        self.e_prioridad   = self._lbl_combo("Prioridad:", 4, TareaModel.PRIORIDADES)
        self.e_estado      = self._lbl_combo("Estado:", 5, TareaModel.ESTADOS)
        self.e_responsable = self._lbl_entry("Responsable (código):", 6)
        self.e_f_asignacion= self._lbl_date ("Fecha Asignación:",    7)
        self.e_f_limite    = self._lbl_date ("Fecha Límite:",        8)
        self.e_avance      = self._lbl_entry_numeric("% Avance (0-100):", 9)
        self.e_dependencias= self._lbl_entry("Dependencias:",        10, width=30)

    def _get_form_values(self):
        return (
            self._get(self.e_codigo),
            self._get(self.e_videojuego),
            self._get(self.e_modulo),
            self._get(self.e_descripcion),
            self._get(self.e_prioridad),
            self._get(self.e_estado),
            self._get(self.e_responsable),
            self._get(self.e_f_asignacion),
            self._get(self.e_f_limite),
            self._get(self.e_avance) or "0",
            self._get(self.e_dependencias),
        )

    def _fill_form(self, v):
        widgets = [self.e_codigo, self.e_videojuego, self.e_modulo,
                   self.e_descripcion, self.e_prioridad, self.e_estado,
                   self.e_responsable, self.e_f_asignacion, self.e_f_limite,
                   self.e_avance, self.e_dependencias]
        for w, val in zip(widgets, v):
            self._set_entry(w, val)

    def _clear(self):
        for w in [self.e_codigo, self.e_videojuego, self.e_modulo,
                  self.e_descripcion, self.e_prioridad, self.e_estado,
                  self.e_responsable, self.e_avance, self.e_dependencias]:
            self._set_entry(w, "")

    def _validate(self):
        vals = self._get_form_values()
        if not validar_requerido(vals[0], "Código Tarea"):     return None
        if not validar_requerido(vals[1], "Código Videojuego"): return None
        if not validar_requerido(vals[2], "Módulo"):            return None
        if not validar_requerido(vals[3], "Descripción"):       return None
        if not validar_longitud(vals[3], "Descripción", 3, 500): return None
        if not validar_numerico(vals[9], "% Avance",
                                allow_decimal=False, min_val=0, max_val=100):
            return None
        return vals

    def _insert(self):
        vals = self._validate()
        if vals is None: return
        m = TareaModel(*vals)
        r = self._repo.insertar(m)
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Tarea guardada correctamente.")
            self._clear(); self._show_all()

    def _update(self):
        vals = self._validate()
        if vals is None: return
        if not confirmar_operacion("actualizar", f"Tarea: {vals[0]}"): return
        m = TareaModel(*vals)
        r = self._repo.actualizar(m)
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Tarea actualizada.")
            self._show_all()

    def _delete(self):
        codigo = self._get(self.e_codigo)
        if not validar_requerido(codigo, "Código Tarea"): return
        if not confirmar_operacion("eliminar", f"Tarea: {codigo}"): return
        r = self._repo.eliminar(codigo)
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Tarea eliminada.")
            self._clear(); self._show_all()

    def _show_all(self):
        r = self._repo.buscar("")
        self._populate_tree(r)

    def _search(self):
        term = self.search_var.get().strip()
        r = self._repo.buscar(term)
        self._populate_tree(r)


# ─────────────────────────────────────────────────────────────
#  TAB 4 — ASSETS GRÁFICOS
# ─────────────────────────────────────────────────────────────
class AssetGraficoTab(BaseTab):

    TAB_TITLE = "Assets Gráficos"

    def __init__(self, parent, db, theme_manager=None):
        self._repo = AssetGraficoRepository(db)
        self._thumb = None
        self._img_path = None
        super().__init__(parent, db, theme_manager)

    def _build_form(self):
        self.e_codigo       = self._lbl_entry("Código Asset *:", 0)
        self.e_nombre       = self._lbl_entry("Nombre *:",       1, width=30)
        self.e_tipo         = self._lbl_combo("Tipo *:", 2, AssetGraficoModel.TIPOS)
        self.e_descripcion  = self._lbl_entry("Descripción:",    3, width=30)
        self.e_formato      = self._lbl_entry("Formato:",        4)
        self.e_resolucion   = self._lbl_entry("Resolución:",     5)
        self.e_artista      = self._lbl_entry("Artista (código):", 6)
        self.e_version      = self._lbl_entry("Versión:",        7)
        self.e_f_modif      = self._lbl_date ("Fecha Modificación:", 8)
        self.e_requisitos   = self._lbl_entry("Requisitos Técnicos:", 9, width=30)
        self.e_estado_apr   = self._lbl_combo("Estado Aprobación:", 10,
                                 AssetGraficoModel.ESTADOS)
        self.e_videojuego   = self._lbl_entry("Código Videojuego:", 11)

        # ── Vista previa del asset ─────────────────────────────
        ttk.Separator(self.form_frame, orient="horizontal").grid(
            row=12, column=0, columnspan=2, sticky="ew", pady=8)
        ttk.Label(self.form_frame, text=f"{ICONS['asset']} Vista previa del asset:",
                  font=("Segoe UI", 9, "bold")).grid(
            row=13, column=0, columnspan=2, sticky="w", pady=(0, 4))

        self._img_label = ttk.Label(self.form_frame, text="Sin imagen",
                                    relief="solid", width=22)
        self._img_label.grid(row=14, column=0, columnspan=2,
                             pady=4, ipady=30)

        bf = ttk.Frame(self.form_frame)
        bf.grid(row=15, column=0, columnspan=2)
        ttk.Button(bf, text=f"{ICONS['image']} Cargar imagen",
                   command=self._select_image).pack(side=tk.LEFT, padx=2)
        ttk.Button(bf, text="✖ Quitar",
                   command=self._clear_image).pack(side=tk.LEFT, padx=2)

    def _select_image(self):
        if not PILLOW_OK:
            messagebox.showwarning("Pillow no instalado",
                "Instala Pillow: pip install Pillow")
            return
        path = seleccionar_imagen(self)
        if path:
            ok, msg = validar_imagen(path)
            if not ok:
                messagebox.showerror("Imagen inválida", msg)
                return
            self._img_path = path
            thumb = cargar_thumbnail(path)
            if thumb:
                self._thumb = thumb
                self._img_label.configure(image=thumb, text="")
            else:
                self._img_label.configure(
                    text=f"🖼 {path.split('/')[-1]}")
            # Auto-completar formato si está vacío
            ext = path.rsplit(".", 1)[-1].upper()
            if not self._get(self.e_formato):
                self._set_entry(self.e_formato, ext)

    def _clear_image(self):
        self._img_path = None
        self._thumb    = None
        self._img_label.configure(image="", text="Sin imagen")

    def _get_form_values(self):
        return (
            self._get(self.e_codigo),
            self._get(self.e_nombre),
            self._get(self.e_tipo),
            self._get(self.e_descripcion),
            self._get(self.e_formato),
            self._get(self.e_resolucion),
            self._get(self.e_artista),
            self._get(self.e_version) or "1.0",
            self._get(self.e_f_modif),
            self._get(self.e_requisitos),
            self._get(self.e_estado_apr),
            self._get(self.e_videojuego),
        )

    def _fill_form(self, v):
        widgets = [self.e_codigo, self.e_nombre, self.e_tipo,
                   self.e_descripcion, self.e_formato, self.e_resolucion,
                   self.e_artista, self.e_version, self.e_f_modif,
                   self.e_requisitos, self.e_estado_apr, self.e_videojuego]
        for w, val in zip(widgets, v):
            self._set_entry(w, val)

    def _clear(self):
        for w in [self.e_codigo, self.e_nombre, self.e_tipo,
                  self.e_descripcion, self.e_formato, self.e_resolucion,
                  self.e_artista, self.e_version, self.e_requisitos,
                  self.e_estado_apr, self.e_videojuego]:
            self._set_entry(w, "")
        self._clear_image()

    def _validate(self):
        vals = self._get_form_values()
        if not validar_requerido(vals[0], "Código Asset"): return None
        if not validar_requerido(vals[1], "Nombre"):        return None
        if not validar_longitud(vals[1], "Nombre", 2, 150): return None
        if not validar_requerido(vals[2], "Tipo"):          return None
        return vals

    def _insert(self):
        vals = self._validate()
        if vals is None: return
        r = self._repo.insertar(AssetGraficoModel(*vals))
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Asset guardado correctamente.")
            self._clear(); self._show_all()

    def _update(self):
        vals = self._validate()
        if vals is None: return
        if not confirmar_operacion("actualizar", f"Asset: {vals[1]}"): return
        r = self._repo.actualizar(AssetGraficoModel(*vals))
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Asset actualizado.")
            self._show_all()

    def _delete(self):
        codigo = self._get(self.e_codigo)
        if not validar_requerido(codigo, "Código Asset"): return
        if not confirmar_operacion("eliminar", f"Asset: {codigo}"): return
        r = self._repo.eliminar(codigo)
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Asset eliminado.")
            self._clear(); self._show_all()

    def _show_all(self):
        r = self._repo.obtener_todos()
        self._populate_tree(r)

    def _search(self):
        term = self.search_var.get().strip()
        r = self._repo.buscar(term) if term else self._repo.obtener_todos()
        self._populate_tree(r)
