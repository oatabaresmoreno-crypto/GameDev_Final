"""
config/database.py
Conexión centralizada a la base de datos MySQL.
"""
import mysql.connector
from tkinter import messagebox


class DatabaseConnector:
    def __init__(self, host="localhost", user="root", password="", database="gamedev"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
        self.cursor = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            self.cursor = self.connection.cursor()
            print("✅ Conexión establecida a la base de datos.")
        except mysql.connector.Error as e:
            messagebox.showerror("Error de conexión", f"No se pudo conectar:\n{e}")

    def disconnect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("🔌 Conexión cerrada.")

    def execute_procedure(self, procedure_name, *args):
        try:
            self.cursor.callproc(procedure_name, args)
            results = []
            for result in self.cursor.stored_results():
                rows = result.fetchall()
                if rows:
                    headers = [i[0] for i in result.description]
                    results.append((headers, rows))
            self.connection.commit()
            return results
        except mysql.connector.Error as e:
            self.connection.rollback()
            messagebox.showerror("Error BD", f"Error en {procedure_name}:\n{e}")
            return None
