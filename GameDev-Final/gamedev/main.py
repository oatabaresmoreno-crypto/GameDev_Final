"""
main.py
Punto de entrada de la aplicación GameDev Management.
Ejecutar: python main.py
"""
import sys
import os

# Asegurar que el directorio raíz esté en el path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import DatabaseConnector, DB_CONFIG
from controllers import GameDevApp


def main():
    # ── Conectar a la base de datos ──────────────────────────
    db = DatabaseConnector(**DB_CONFIG)
    db.connect()

    if not db.connection:
        print("❌ No se pudo conectar a la base de datos. Verifica config/settings.py")
        return

    # ── Iniciar la aplicación ────────────────────────────────
    app = GameDevApp(db)
    app.mainloop()

    # ── Desconectar al cerrar ────────────────────────────────
    db.disconnect()


if __name__ == "__main__":
    main()
