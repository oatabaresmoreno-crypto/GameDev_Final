"""
config/settings.py
Configuración de la aplicación: temas, constantes, rutas de iconos.
"""

# ── Conexión ────────────────────────────────────────────────
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",        # ← cambia tu contraseña aquí
    "database": "gamedev"
}

# ── Tamaño ventana ───────────────────────────────────────────
WINDOW_SIZE = "1200x800"
APP_TITLE   = "🎮 GameDev Management"

# ── Formatos de imagen soportados ───────────────────────────
SUPPORTED_IMAGE_FORMATS = [("Imágenes", "*.jpg *.jpeg *.png *.gif"),
                            ("JPEG", "*.jpg *.jpeg"),
                            ("PNG",  "*.png"),
                            ("GIF",  "*.gif"),
                            ("Todos", "*.*")]
MAX_IMAGE_SIZE_MB = 5
IMAGE_THUMB_SIZE  = (120, 120)

# ── Temas ────────────────────────────────────────────────────
THEMES = {
    "oscuro": {
        "bg":           "#1a1a2e",
        "bg2":          "#16213e",
        "bg3":          "#0f3460",
        "fg":           "#e0e0e0",
        "fg2":          "#a0a0b0",
        "accent":       "#e94560",
        "accent2":      "#533483",
        "success":      "#4caf50",
        "warning":      "#ff9800",
        "danger":       "#f44336",
        "entry_bg":     "#0d1b2a",
        "entry_fg":     "#e0e0e0",
        "tree_bg":      "#0d1b2a",
        "tree_sel":     "#e94560",
        "btn_bg":       "#533483",
        "btn_fg":       "#ffffff",
        "header_bg":    "#0f3460",
        "border":       "#2a2a4a",
        "name":         "Oscuro",
    },
    "claro": {
        "bg":           "#f5f5f5",
        "bg2":          "#ffffff",
        "bg3":          "#e8eaf6",
        "fg":           "#212121",
        "fg2":          "#757575",
        "accent":       "#3f51b5",
        "accent2":      "#7c4dff",
        "success":      "#388e3c",
        "warning":      "#f57c00",
        "danger":       "#d32f2f",
        "entry_bg":     "#ffffff",
        "entry_fg":     "#212121",
        "tree_bg":      "#ffffff",
        "tree_sel":     "#3f51b5",
        "btn_bg":       "#3f51b5",
        "btn_fg":       "#ffffff",
        "header_bg":    "#3f51b5",
        "border":       "#cccccc",
        "name":         "Claro",
    }
}

# ── Iconos unicode para botones / menús ─────────────────────
ICONS = {
    "save":    "💾",
    "update":  "✏️",
    "delete":  "🗑️",
    "clear":   "🧹",
    "search":  "🔍",
    "refresh": "🔄",
    "excel":   "📊",
    "pdf":     "📄",
    "image":   "🖼️",
    "settings":"⚙️",
    "theme":   "🌗",
    "game":    "🎮",
    "user":    "👤",
    "task":    "📋",
    "asset":   "🎨",
    "exit":    "🚪",
    "calendar":"📅",
    "filter":  "🔎",
    "ok":      "✅",
    "cancel":  "❌",
}
