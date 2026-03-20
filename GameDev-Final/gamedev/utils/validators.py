"""
utils/validators.py
Validaciones de campos del formulario.
"""
import re
from tkinter import messagebox


def validar_requerido(valor, nombre_campo):
    """Valida que un campo no esté vacío."""
    if not valor or str(valor).strip() == "":
        messagebox.showwarning("Campo requerido", f"El campo '{nombre_campo}' es obligatorio.")
        return False
    return True


def validar_numerico(valor, nombre_campo, allow_decimal=True, min_val=None, max_val=None):
    """Valida que el valor sea numérico (entero o decimal)."""
    if valor is None or str(valor).strip() == "":
        return True  # Vacío permitido si no es requerido
    try:
        num = float(valor) if allow_decimal else int(valor)
        if min_val is not None and num < min_val:
            messagebox.showwarning("Valor inválido",
                f"'{nombre_campo}' debe ser mayor o igual a {min_val}.")
            return False
        if max_val is not None and num > max_val:
            messagebox.showwarning("Valor inválido",
                f"'{nombre_campo}' debe ser menor o igual a {max_val}.")
            return False
        return True
    except ValueError:
        messagebox.showerror("Error de validación",
            f"'{nombre_campo}' solo acepta valores numéricos.\nValor ingresado: '{valor}'")
        return False


def validar_email(valor, nombre_campo="Email"):
    """Valida formato de correo electrónico con expresión regular."""
    if not valor or str(valor).strip() == "":
        return True  # Vacío permitido
    patron = r'^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$'
    if not re.match(patron, str(valor).strip()):
        messagebox.showwarning("Email inválido",
            f"'{nombre_campo}' no tiene un formato válido.\nEjemplo: usuario@dominio.com")
        return False
    return True


def validar_longitud(valor, nombre_campo, min_len=None, max_len=None):
    """Valida longitud mínima y máxima de un texto."""
    if valor is None:
        valor = ""
    val = str(valor).strip()
    if min_len is not None and len(val) < min_len:
        messagebox.showwarning("Texto muy corto",
            f"'{nombre_campo}' debe tener al menos {min_len} caracteres.\n"
            f"Actual: {len(val)} caracteres.")
        return False
    if max_len is not None and len(val) > max_len:
        messagebox.showwarning("Texto muy largo",
            f"'{nombre_campo}' no puede superar {max_len} caracteres.\n"
            f"Actual: {len(val)} caracteres.")
        return False
    return True


def validar_sin_caracteres_especiales(valor, nombre_campo, permitir=" ,-_."):
    """
    Valida que el valor no contenga caracteres especiales
    más allá de los permitidos explícitamente.
    """
    if not valor:
        return True
    patron = r'[^a-zA-Z0-9áéíóúÁÉÍÓÚñÑüÜ' + re.escape(permitir) + r']'
    if re.search(patron, str(valor)):
        messagebox.showwarning("Caracteres no permitidos",
            f"'{nombre_campo}' contiene caracteres especiales no válidos.\n"
            f"Permitidos: letras, números y: {permitir}")
        return False
    return True


def confirmar_operacion(operacion="eliminar", detalle=""):
    """Muestra un diálogo de confirmación antes de operaciones críticas."""
    return messagebox.askyesno(
        "Confirmar operación",
        f"¿Está seguro de que desea {operacion}?\n{detalle}\n\nEsta acción no se puede deshacer.",
        icon="warning"
    )


def validar_codigo(valor, nombre_campo="Código", min_len=2, max_len=30):
    """Valida un código de identificación."""
    if not validar_requerido(valor, nombre_campo):
        return False
    if not validar_longitud(valor, nombre_campo, min_len, max_len):
        return False
    return True


def registrar_solo_numeros(P):
    """
    Función de validación para widgets Entry de Tkinter.
    Uso: vcmd = (root.register(registrar_solo_numeros), '%P')
    """
    if P == "" or P.replace(".", "", 1).replace("-", "", 1).isdigit():
        return True
    return False
