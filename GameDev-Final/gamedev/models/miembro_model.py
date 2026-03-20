"""
models/miembro_model.py
Modelo de datos para MiembroEquipo.
"""


class MiembroEquipoModel:
    def __init__(self, codigo_empleado=None, nombres=None, apellidos=None,
                 especialidad=None, habilidades_especificas=None,
                 experiencia_previa=None):
        self.codigo_empleado         = codigo_empleado
        self.nombres                 = nombres
        self.apellidos               = apellidos
        self.especialidad            = especialidad
        self.habilidades_especificas = habilidades_especificas
        self.experiencia_previa      = experiencia_previa

    def to_tuple(self):
        return (self.codigo_empleado, self.nombres, self.apellidos,
                self.especialidad, self.habilidades_especificas,
                self.experiencia_previa)

    @classmethod
    def from_row(cls, row):
        return cls(*row[:6])

    ESPECIALIDADES = ["programacion", "arte", "diseno", "musica", "testing"]


class MiembroRepository:
    def __init__(self, db):
        self.db = db

    def insertar(self, m: MiembroEquipoModel):
        return self.db.execute_procedure("sp_InsertMiembroEquipo", *m.to_tuple())

    def actualizar(self, m: MiembroEquipoModel):
        return self.db.execute_procedure("sp_UpdateMiembroEquipo", *m.to_tuple())

    def eliminar(self, codigo: str):
        return self.db.execute_procedure("sp_DeleteMiembroEquipo", codigo)

    def obtener_todos(self):
        return self.db.execute_procedure("sp_GetAllMiembrosEquipo")

    def buscar(self, termino: str):
        return self.db.execute_procedure("sp_SearchMiembrosEquipo", termino)

    def obtener_combo(self):
        return self.db.execute_procedure("sp_GetMiembrosCombo")
