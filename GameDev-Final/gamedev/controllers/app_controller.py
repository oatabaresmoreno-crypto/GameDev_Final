"""
controllers/app_controller.py
Controlador principal de la aplicación GameDev Management.
Gestiona la ventana raíz, el Notebook, el favicon y el selector de temas.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from config.settings import WINDOW_SIZE, APP_TITLE, ICONS, THEMES
from utils.theme_manager import ThemeManager
from views import VideoJuegoTab, MiembroEquipoTab, TareaTab, AssetGraficoTab


class GameDevApp(tk.Tk):
    """
    Controlador principal de la aplicación.
    Hereda de tk.Tk y coordina todas las pestañas y el tema.
    """

    def __init__(self, db):
        super().__init__()
        self.db = db

        # ── Configuración ventana ────────────────────────────
        self.title(APP_TITLE)
        self.geometry(WINDOW_SIZE)
        self.minsize(900, 600)
        self.resizable(True, True)

        # ── Favicon ──────────────────────────────────────────
        self._set_favicon()

        # ── Theme Manager ─────────────────────────────────────
        self.theme_mgr = ThemeManager(self, tema_inicial="oscuro")

        # ── Barra de menú / toolbar ───────────────────────────
        self._build_toolbar()

        # ── Notebook con pestañas ─────────────────────────────
        self._build_notebook()

        # ── Barra de estado ───────────────────────────────────
        self._build_statusbar()

        # Protocolo de cierre
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    # ── Favicon ──────────────────────────────────────────────
    def _set_favicon(self):
        """Crea un favicon dinámico usando un canvas pequeño."""
        try:
            import io
            from PIL import Image, ImageDraw, ImageTk
            img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            # Fondo redondeado
            draw.ellipse([2, 2, 30, 30], fill=(233, 69, 96, 255))
            # Símbolo del joystick
            draw.text((8, 7), "🎮", fill="white")
            self._favicon = ImageTk.PhotoImage(img)
            self.iconphoto(True, self._favicon)
        except Exception:
            # Si Pillow no está instalado, usar icono de texto
            try:
                img = tk.PhotoImage(width=1, height=1)
                self.iconphoto(True, img)
            except Exception:
                pass

    # ── Toolbar ───────────────────────────────────────────────
    def _build_toolbar(self):
        toolbar = ttk.Frame(self, style="Card.TFrame")
        toolbar.pack(fill=tk.X, side=tk.TOP)

        # Título de la app
        ttk.Label(toolbar, text=f"  {APP_TITLE}",
                  style="Title.TLabel").pack(side=tk.LEFT, padx=8, pady=6)

        # Spacer
        ttk.Frame(toolbar).pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Botón de tema
        self._btn_tema = ttk.Button(
            toolbar,
            text=f"{ICONS['theme']} Tema: Oscuro",
            command=self._toggle_theme
        )
        self._btn_tema.pack(side=tk.RIGHT, padx=8, pady=4)

        ttk.Separator(self, orient="horizontal").pack(fill=tk.X)

    # ── Notebook ─────────────────────────────────────────────
    def _build_notebook(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True,
                           padx=6, pady=(4, 0))

        # Crear pestañas pasando db y theme_manager
        tabs = [
            (f"{ICONS['game']}  Videojuegos", VideoJuegoTab),
            (f"{ICONS['user']}  Miembros",    MiembroEquipoTab),
            (f"{ICONS['task']}  Tareas",      TareaTab),
            (f"{ICONS['asset']}  Assets",     AssetGraficoTab),
        ]
        for label, TabClass in tabs:
            tab = TabClass(self.notebook, self.db, self.theme_mgr)
            self.notebook.add(tab, text=label)

    # ── Status bar ────────────────────────────────────────────
    def _build_statusbar(self):
        bar = ttk.Frame(self, style="Card.TFrame")
        bar.pack(fill=tk.X, side=tk.BOTTOM)

        ttk.Separator(self, orient="horizontal").pack(
            fill=tk.X, side=tk.BOTTOM)

        self._status_var = tk.StringVar(
            value=f"  {ICONS['ok']} Conectado a la base de datos gamedev")
        ttk.Label(bar, textvariable=self._status_var,
                  style="Subtitle.TLabel").pack(side=tk.LEFT, pady=3)

        # Versión / créditos
        ttk.Label(bar, text="GameDev Management v1.0  ",
                  style="Subtitle.TLabel").pack(side=tk.RIGHT, pady=3)

    # ── Toggle tema ──────────────────────────────────────────
    def _toggle_theme(self):
        self.theme_mgr.alternar()
        nombre = THEMES[self.theme_mgr.tema]["name"]
        self._btn_tema.configure(text=f"{ICONS['theme']} Tema: {nombre}")
        self._status_var.set(
            f"  {ICONS['ok']} Tema cambiado a: {nombre}")

    # ── Cierre ────────────────────────────────────────────────
    def _on_close(self):
        if messagebox.askyesno("Salir", "¿Desea cerrar la aplicación?"):
            self.db.disconnect()
            self.destroy()
