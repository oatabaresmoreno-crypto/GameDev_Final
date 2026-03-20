"""
utils/image_handler.py
Manejo profesional de imágenes con Pillow.
Redimensionamiento, filtros, conversión de formatos, validación.
"""
import os
import io
from tkinter import messagebox, filedialog
from config.settings import SUPPORTED_IMAGE_FORMATS, IMAGE_THUMB_SIZE, MAX_IMAGE_SIZE_MB

try:
    from PIL import Image, ImageTk, ImageFilter, ImageEnhance
    PILLOW_OK = True
except ImportError:
    PILLOW_OK = False


def verificar_pillow():
    if not PILLOW_OK:
        messagebox.showerror("Librería faltante",
            "Pillow no está instalado.\nEjecuta: pip install Pillow")
        return False
    return True


def seleccionar_imagen(parent=None):
    """
    Abre el diálogo de selección de archivo de imagen.
    Retorna la ruta o None si se cancela.
    """
    filepath = filedialog.askopenfilename(
        title="Seleccionar imagen",
        filetypes=SUPPORTED_IMAGE_FORMATS,
        parent=parent
    )
    return filepath if filepath else None


def validar_imagen(filepath):
    """
    Valida formato y tamaño del archivo de imagen.
    Retorna (True, None) si es válida, (False, mensaje) si no.
    """
    if not filepath or not os.path.exists(filepath):
        return False, "El archivo no existe."

    # Validar tamaño
    size_mb = os.path.getsize(filepath) / (1024 * 1024)
    if size_mb > MAX_IMAGE_SIZE_MB:
        return False, f"El archivo pesa {size_mb:.1f} MB. Máximo permitido: {MAX_IMAGE_SIZE_MB} MB."

    # Validar formato con Pillow
    if not PILLOW_OK:
        return True, None

    try:
        with Image.open(filepath) as img:
            fmt = img.format.upper() if img.format else ""
            if fmt not in ("JPEG", "JPG", "PNG", "GIF"):
                return False, f"Formato '{fmt}' no soportado. Use JPG, PNG o GIF."
    except Exception as e:
        return False, f"No se pudo leer la imagen: {e}"

    return True, None


def cargar_thumbnail(filepath, size=None):
    """
    Carga una imagen y la convierte en thumbnail para mostrar en Tkinter.
    Retorna un objeto ImageTk.PhotoImage o None.
    """
    if not verificar_pillow():
        return None
    if not filepath or not os.path.exists(filepath):
        return None

    size = size or IMAGE_THUMB_SIZE
    try:
        img = Image.open(filepath)
        img.thumbnail(size, Image.LANCZOS)

        # Convertir a RGBA para soporte de transparencia
        if img.mode not in ("RGB", "RGBA"):
            img = img.convert("RGBA")

        return ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"Error cargando thumbnail: {e}")
        return None


def redimensionar_imagen(filepath, ancho, alto, mantener_proporcion=True):
    """
    Redimensiona una imagen y la guarda en el mismo archivo.
    """
    if not verificar_pillow():
        return False
    try:
        img = Image.open(filepath)
        if mantener_proporcion:
            img.thumbnail((ancho, alto), Image.LANCZOS)
        else:
            img = img.resize((ancho, alto), Image.LANCZOS)
        img.save(filepath)
        return True
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo redimensionar: {e}")
        return False


def convertir_formato(filepath_origen, formato_destino="PNG"):
    """
    Convierte una imagen a otro formato.
    Retorna la ruta del nuevo archivo.
    """
    if not verificar_pillow():
        return None
    try:
        base = os.path.splitext(filepath_origen)[0]
        destino = f"{base}.{formato_destino.lower()}"
        img = Image.open(filepath_origen)
        if img.mode in ("RGBA", "P") and formato_destino.upper() == "JPEG":
            img = img.convert("RGB")
        img.save(destino, format=formato_destino.upper())
        return destino
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo convertir: {e}")
        return None


def imagen_a_bytes(filepath):
    """Convierte una imagen a bytes para guardar en base de datos."""
    if not filepath or not os.path.exists(filepath):
        return None
    try:
        with open(filepath, "rb") as f:
            return f.read()
    except Exception:
        return None


def bytes_a_photoimage(data_bytes, size=None):
    """Convierte bytes a ImageTk.PhotoImage para mostrar en Tkinter."""
    if not verificar_pillow() or not data_bytes:
        return None
    size = size or IMAGE_THUMB_SIZE
    try:
        img = Image.open(io.BytesIO(data_bytes))
        img.thumbnail(size, Image.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"Error convirtiendo bytes a imagen: {e}")
        return None


def aplicar_filtro(filepath, tipo_filtro="BLUR"):
    """
    Aplica un filtro a una imagen y la guarda.
    Tipos: BLUR, SHARPEN, CONTOUR, EMBOSS
    """
    if not verificar_pillow():
        return False
    filtros = {
        "BLUR":    ImageFilter.BLUR,
        "SHARPEN": ImageFilter.SHARPEN,
        "CONTOUR": ImageFilter.CONTOUR,
        "EMBOSS":  ImageFilter.EMBOSS,
    }
    try:
        f = filtros.get(tipo_filtro.upper(), ImageFilter.BLUR)
        img = Image.open(filepath)
        img_filtrada = img.filter(f)
        img_filtrada.save(filepath)
        return True
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo aplicar filtro: {e}")
        return False
