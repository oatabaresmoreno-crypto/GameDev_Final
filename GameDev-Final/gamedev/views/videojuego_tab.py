"""
views/videojuego_tab.py
Vista/Controlador para la pestaña de Videojuegos.
Incluye imagen de portada con Pillow.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from views.base_tab import BaseTab
from models import VideojuegoModel, VideojuegoRepository
from utils.validators import (validar_requerido, validar_numerico,
                               validar_longitud, confirmar_operacion)
from utils.image_handler import (seleccionar_imagen, validar_imagen,
                                 cargar_thumbnail, PILLOW_OK)
from config.settings import ICONS


class VideoJuegoTab(BaseTab):

    TAB_TITLE = "Videojuegos"

    def __init__(self, parent, db, theme_manager=None):
        self._repo  = VideojuegoRepository(db)
        self._thumb = None   # Referencia al thumbnail (evita GC)
        self._img_path = None
        super().__init__(parent, db, theme_manager)

    def _build_form(self):
        f = self.form_frame

        self.e_codigo      = self._lbl_entry("Código Único *:", 0)
        self.e_titulo      = self._lbl_entry("Título *:",       1, width=28)
        self.e_genero      = self._lbl_combo("Género *:", 2,
                                VideojuegoModel.GENEROS)
        self.e_plataformas = self._lbl_combo("Plataformas *:", 3,
                                VideojuegoModel.PLATAFORMAS)
        self.e_clas_tipo   = self._lbl_combo("Clasificación tipo:", 4,
                                VideojuegoModel.CLAS_TIPOS)
        self.e_clas_valor  = self._lbl_entry("Clasificación valor:", 5)
        self.e_f_inicio    = self._lbl_date ("Fecha Inicio *:", 6)
        self.e_f_lanz      = self._lbl_date ("Fecha Lanzamiento:", 7)
        self.e_presupuesto = self._lbl_entry_numeric("Presupuesto ($):", 8)
        self.e_motor       = self._lbl_entry("Motor Gráfico:", 9)
        self.e_equipo      = self._lbl_entry("Equipo:", 10, width=28)
        self.e_estado      = self._lbl_combo("Estado:", 11,
                                VideojuegoModel.ESTADOS)

        # ── Sección imagen de portada ────────────────────────
        ttk.Separator(f, orient="horizontal").grid(
            row=12, column=0, columnspan=2, sticky="ew", pady=8)
        ttk.Label(f, text=f"{ICONS['image']} Imagen de portada:",
                  font=("Segoe UI", 9, "bold")).grid(
            row=13, column=0, columnspan=2, sticky="w", pady=(0, 4))

        self._img_label = ttk.Label(f, text="Sin imagen",
                                    relief="solid", width=22)
        self._img_label.grid(row=14, column=0, columnspan=2,
                             pady=4, ipady=30)

        btn_img_frame = ttk.Frame(f)
        btn_img_frame.grid(row=15, column=0, columnspan=2)
        ttk.Button(btn_img_frame, text=f"{ICONS['image']} Seleccionar",
                   command=self._select_image).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_img_frame, text="✖ Quitar",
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
                self._img_label.configure(text=f"📷 {path.split('/')[-1]}")

    def _clear_image(self):
        self._img_path = None
        self._thumb    = None
        self._img_label.configure(image="", text="Sin imagen")

    def _get_form_values(self):
        return (
            self._get(self.e_codigo),
            self._get(self.e_titulo),
            self._get(self.e_genero),
            self._get(self.e_plataformas),
            self._get(self.e_clas_tipo),
            self._get(self.e_clas_valor),
            self._get(self.e_f_inicio),
            self._get(self.e_f_lanz),
            self._get(self.e_presupuesto),
            self._get(self.e_motor),
            self._get(self.e_equipo),
            self._get(self.e_estado),
        )

    def _fill_form(self, v):
        fields = [self.e_codigo, self.e_titulo, self.e_genero,
                  self.e_plataformas, self.e_clas_tipo, self.e_clas_valor,
                  self.e_f_inicio, self.e_f_lanz, self.e_presupuesto,
                  self.e_motor, self.e_equipo, self.e_estado]
        for w, val in zip(fields, v):
            self._set_entry(w, val)

    def _clear(self):
        for w in [self.e_codigo, self.e_titulo, self.e_genero,
                  self.e_plataformas, self.e_clas_tipo, self.e_clas_valor,
                  self.e_presupuesto, self.e_motor, self.e_equipo, self.e_estado]:
            self._set_entry(w, "")
        self._clear_image()

    def _validate(self):
        vals = self._get_form_values()
        if not validar_requerido(vals[0], "Código Único"):   return None
        if not validar_longitud(vals[0], "Código", 2, 20):   return None
        if not validar_requerido(vals[1], "Título"):          return None
        if not validar_longitud(vals[1], "Título", 2, 150):   return None
        if not validar_requerido(vals[2], "Género"):          return None
        if not validar_requerido(vals[3], "Plataformas"):     return None
        if vals[8] and not validar_numerico(vals[8], "Presupuesto",
                                            allow_decimal=True, min_val=0):
            return None
        return vals

    def _insert(self):
        vals = self._validate()
        if vals is None: return
        modelo = VideojuegoModel(*vals)
        r = self._repo.insertar(modelo)
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Videojuego guardado correctamente.")
            self._clear(); self._show_all()

    def _update(self):
        vals = self._validate()
        if vals is None: return
        if not confirmar_operacion("actualizar",
                f"Videojuego: {vals[1]} ({vals[0]})"): return
        modelo = VideojuegoModel(*vals)
        r = self._repo.actualizar(modelo)
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Videojuego actualizado.")
            self._show_all()

    def _delete(self):
        codigo = self._get(self.e_codigo)
        if not validar_requerido(codigo, "Código Único"): return
        if not confirmar_operacion("eliminar",
                f"Videojuego código: {codigo}"): return
        r = self._repo.eliminar(codigo)
        if r is not None:
            messagebox.showinfo("✅ Éxito", "Videojuego eliminado.")
            self._clear(); self._show_all()

    def _show_all(self):
        r = self._repo.obtener_todos()
        self._populate_tree(r)

    def _search(self):
        term = self.search_var.get().strip()
        r = self._repo.buscar(term) if term else self._repo.obtener_todos()
        self._populate_tree(r)
