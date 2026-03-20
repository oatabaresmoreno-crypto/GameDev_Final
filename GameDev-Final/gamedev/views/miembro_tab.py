"""
views/miembro_tab.py
Vista/Controlador para la pestaña de Miembros del Equipo.
Incluye campo de imagen de perfil con Pillow.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from views.base_tab import BaseTab
from models import MiembroEquipoModel, MiembroRepository
from utils.validators import (validar_requerido, validar_longitud,
                               confirmar_operacion)
from utils.image_handler import (seleccionar_imagen, validar_imagen,
                                 cargar_thumbnail, PILLOW_OK)
from config.settings import ICONS


class MiembroEquipoTab(BaseTab):

    TAB_TITLE = "Miembros del Equipo"

    def __init__(self, parent, db, theme_manager=None):
        self._repo  = MiembroRepository(db)
        self._thumb = None
        self._img_path = None
        super().__init__(parent, db, theme_manager)

    def _build_form(self):
        self.e_codigo       = self._lbl_entry("Código Empleado *:", 0)
        self.e_nombres      = self._lbl_entry("Nombres *:",         1, width=28)
        self.e_apellidos    = self._lbl_entry("Apellidos *:",       2, width=28)
        self.e_especialidad = self._lbl_combo("Especialidad *:", 3,
                                 MiembroEquipoModel.ESPECIALIDADES)
        self.e_habilidades  = self._lbl_entry("Habilidades:",      4, width=30)
        self.e_experiencia  = self._lbl_entry("Experiencia Previa:", 5, width=30)

        # ── Imagen de perfil ──────────────────────────────────
        ttk.Separator(self.form_frame, orient="horizontal").grid(
            row=6, column=0, columnspan=2, sticky="ew", pady=8)
        ttk.Label(self.form_frame, text=f"{ICONS['user']} Foto de perfil:",
                  font=("Segoe UI", 9, "bold")).grid(
            row=7, column=0, columnspan=2, sticky="w", pady=(0, 4))

        self._img_label = ttk.Label(self.form_frame, text="Sin foto",
                                    relief="solid", width=22)
        self._img_label.grid(row=8, column=0, columnspan=2,
                             pady=4, ipady=30)

        bf = ttk.Frame(self.form_frame)
        bf.grid(row=9, column=0, columnspan=2)
        ttk.Button(bf, text=f"{ICONS['image']} Seleccionar",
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
                self._img_label.configure(text=f"👤 {path.split('/')[-1]}")

    def _clear_image(self):
        self._img_path = None
        self._thumb    = None
        self._img_label.configure(image="", text="Sin foto")

    def _get_form_values(self):
        return (
            self._get(self.e_codigo),
            self._get(self.e_nombres),
            self._get(self.e_apellidos),
            self._get(self.e_especialidad),
            self._get(self.e_habilidades),
            self._get(self.e_experiencia),
        )

    def _fill_form(self, v):
        for w, val in zip([self.e_codigo, self.e_nombres, self.e_apellidos,
                           self.e_especialidad, self.e_habilidades,
                           self.e_experiencia], v):
            self._set_entry(w, val)

    def _clear(self):
        for w in [self.e_codigo, self.e_nombres, self.e_apellidos,
                  self.e_especialidad, self.e_habilidades, self.e_experiencia]:
            self._set_entry(w, "")
        self._clear_image()

    def _validate(self):
        vals = self._get_form_values()
        if not validar_requerido(vals[0], "Código Empleado"): return None
        if not validar_longitud(vals[0], "Código", 2, 20):     return None
        if not validar_requerido(vals[1], "Nombres"):           return None
        if not validar_longitud(vals[1], "Nombres", 2, 100):    return None
        if not validar_requerido(vals[2], "Apellidos"):         return None
        if not validar_requerido(vals[3], "Especialidad"):      return None
        return vals

    def _insert(self):
        vals = self._validate()
        if vals is None: return
        r = MiembroRepository(self.db).insertar(MiembroEquipoModel(*vals))
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Miembro guardado correctamente.")
            self._clear(); self._show_all()

    def _update(self):
        vals = self._validate()
        if vals is None: return
        if not confirmar_operacion("actualizar",
                f"Miembro: {vals[1]} {vals[2]}"): return
        r = MiembroRepository(self.db).actualizar(MiembroEquipoModel(*vals))
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Miembro actualizado.")
            self._show_all()

    def _delete(self):
        codigo = self._get(self.e_codigo)
        if not validar_requerido(codigo, "Código Empleado"): return
        if not confirmar_operacion("eliminar",
                f"Miembro código: {codigo}"): return
        r = MiembroRepository(self.db).eliminar(codigo)
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Miembro eliminado.")
            self._clear(); self._show_all()

    def _show_all(self):
        r = MiembroRepository(self.db).obtener_todos()
        self._populate_tree(r)

    def _search(self):
        term = self.search_var.get().strip()
        r = (MiembroRepository(self.db).buscar(term)
             if term else MiembroRepository(self.db).obtener_todos())
        self._populate_tree(r)
