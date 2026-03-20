"""
utils/theme_manager.py
Gestión de temas claro/oscuro para la aplicación.
"""
import tkinter as tk
from tkinter import ttk
from config.settings import THEMES


class ThemeManager:
    """
    Controla el tema visual de la aplicación.
    Permite alternar entre tema claro y oscuro en tiempo real.
    """

    def __init__(self, root: tk.Tk, tema_inicial="oscuro"):
        self.root = root
        self._tema_actual = tema_inicial
        self._observers = []  # Callbacks a notificar al cambiar tema
        self._estilo = ttk.Style(root)
        self._aplicar_tema(tema_inicial)

    @property
    def tema(self):
        return self._tema_actual

    @property
    def colores(self):
        return THEMES[self._tema_actual]

    def alternar(self):
        """Alterna entre tema claro y oscuro."""
        nuevo = "claro" if self._tema_actual == "oscuro" else "oscuro"
        self._aplicar_tema(nuevo)
        for cb in self._observers:
            cb(nuevo)

    def registrar_observer(self, callback):
        """Registra un callback que se llama cuando cambia el tema."""
        self._observers.append(callback)

    def _aplicar_tema(self, nombre_tema):
        """Aplica los estilos ttk al tema seleccionado."""
        self._tema_actual = nombre_tema
        c = THEMES[nombre_tema]

        self._estilo.theme_use("clam")

        # ── Ventana principal ────────────────────────────────
        self.root.configure(bg=c["bg"])

        # ── TFrame ───────────────────────────────────────────
        self._estilo.configure("TFrame",          background=c["bg"])
        self._estilo.configure("Card.TFrame",     background=c["bg2"])

        # ── TLabel ───────────────────────────────────────────
        self._estilo.configure("TLabel",
            background=c["bg"], foreground=c["fg"],
            font=("Segoe UI", 10))
        self._estilo.configure("Title.TLabel",
            background=c["bg"], foreground=c["accent"],
            font=("Segoe UI", 15, "bold"))
        self._estilo.configure("Subtitle.TLabel",
            background=c["bg"], foreground=c["fg2"],
            font=("Segoe UI", 9))

        # ── TLabelFrame ──────────────────────────────────────
        self._estilo.configure("TLabelframe",
            background=c["bg2"], foreground=c["accent"],
            bordercolor=c["border"],
            font=("Segoe UI", 9, "bold"))
        self._estilo.configure("TLabelframe.Label",
            background=c["bg2"], foreground=c["accent"],
            font=("Segoe UI", 9, "bold"))

        # ── TEntry ───────────────────────────────────────────
        self._estilo.configure("TEntry",
            fieldbackground=c["entry_bg"],
            foreground=c["entry_fg"],
            insertcolor=c["fg"],
            bordercolor=c["border"])
        self._estilo.map("TEntry",
            fieldbackground=[("focus", c["bg3"])],
            bordercolor=[("focus", c["accent"])])

        # ── TCombobox ────────────────────────────────────────
        self._estilo.configure("TCombobox",
            fieldbackground=c["entry_bg"],
            foreground=c["entry_fg"],
            background=c["bg2"],
            selectbackground=c["accent"],
            selectforeground="#ffffff",
            arrowcolor=c["accent"])
        self._estilo.map("TCombobox",
            fieldbackground=[("readonly", c["entry_bg"])],
            foreground=[("readonly", c["entry_fg"])])

        # ── TButton ──────────────────────────────────────────
        self._estilo.configure("TButton",
            background=c["btn_bg"], foreground=c["btn_fg"],
            font=("Segoe UI", 9, "bold"),
            bordercolor=c["border"],
            focusthickness=0, padding=(8, 5))
        self._estilo.map("TButton",
            background=[("active", c["accent"]), ("pressed", c["accent2"])],
            foreground=[("active", "#ffffff")])

        # Variantes de botón
        self._estilo.configure("Danger.TButton",
            background=c["danger"], foreground="#ffffff")
        self._estilo.map("Danger.TButton",
            background=[("active", "#b71c1c")])

        self._estilo.configure("Success.TButton",
            background=c["success"], foreground="#ffffff")
        self._estilo.map("Success.TButton",
            background=[("active", "#1b5e20")])

        self._estilo.configure("Warning.TButton",
            background=c["warning"], foreground="#ffffff")

        # ── TNotebook ────────────────────────────────────────
        self._estilo.configure("TNotebook",
            background=c["bg"], bordercolor=c["border"],
            tabmargins=[2, 5, 2, 0])
        self._estilo.configure("TNotebook.Tab",
            background=c["bg2"], foreground=c["fg2"],
            padding=[12, 6], font=("Segoe UI", 9))
        self._estilo.map("TNotebook.Tab",
            background=[("selected", c["accent"])],
            foreground=[("selected", "#ffffff")],
            font=[("selected", ("Segoe UI", 9, "bold"))])

        # ── Treeview ─────────────────────────────────────────
        self._estilo.configure("Treeview",
            background=c["tree_bg"],
            foreground=c["fg"],
            fieldbackground=c["tree_bg"],
            rowheight=26,
            font=("Segoe UI", 9))
        self._estilo.configure("Treeview.Heading",
            background=c["header_bg"],
            foreground="#ffffff",
            font=("Segoe UI", 9, "bold"),
            relief="flat")
        self._estilo.map("Treeview",
            background=[("selected", c["tree_sel"])],
            foreground=[("selected", "#ffffff")])
        self._estilo.map("Treeview.Heading",
            background=[("active", c["accent"])])

        # ── TScrollbar ───────────────────────────────────────
        self._estilo.configure("TScrollbar",
            background=c["bg2"], troughcolor=c["bg"],
            arrowcolor=c["fg2"], bordercolor=c["border"])

        # ── TRadiobutton ─────────────────────────────────────
        self._estilo.configure("TRadiobutton",
            background=c["bg2"], foreground=c["fg"],
            font=("Segoe UI", 9))
        self._estilo.map("TRadiobutton",
            background=[("active", c["bg3"])])

        # ── TCheckbutton ─────────────────────────────────────
        self._estilo.configure("TCheckbutton",
            background=c["bg2"], foreground=c["fg"])

        # ── TSeparator ───────────────────────────────────────
        self._estilo.configure("TSeparator", background=c["border"])
