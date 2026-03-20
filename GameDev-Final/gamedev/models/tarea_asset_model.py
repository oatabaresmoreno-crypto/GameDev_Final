"""
models/tarea_model.py
Modelo de datos para Tarea de Desarrollo.
"""


class TareaModel:
    def __init__(self, codigo=None, codigo_videojuego=None, modulo=None,
                 descripcion=None, prioridad="media", estado="pendiente",
                 responsable=None, fecha_asignacion=None, fecha_limite=None,
                 porcentaje_avance=0, dependencias=None):
        self.codigo             = codigo
        self.codigo_videojuego  = codigo_videojuego
        self.modulo             = modulo
        self.descripcion        = descripcion
        self.prioridad          = prioridad
        self.estado             = estado
        self.responsable        = responsable
        self.fecha_asignacion   = fecha_asignacion
        self.fecha_limite       = fecha_limite
        self.porcentaje_avance  = porcentaje_avance
        self.dependencias       = dependencias

    def to_tuple(self):
        return (self.codigo, self.codigo_videojuego, self.modulo,
                self.descripcion, self.prioridad, self.estado,
                self.responsable, self.fecha_asignacion,
                self.fecha_limite, self.porcentaje_avance,
                self.dependencias)

    def to_tuple_update(self):
        """Para sp_UpdateTarea (sin codigo_videojuego)."""
        return (self.codigo, self.modulo, self.descripcion,
                self.prioridad, self.estado, self.responsable,
                self.fecha_asignacion, self.fecha_limite,
                self.porcentaje_avance, self.dependencias)

    MODULOS    = ["jugabilidad", "graficos", "sonido", "ia"]
    PRIORIDADES = ["baja", "media", "alta", "critica"]
    ESTADOS    = ["pendiente", "en proceso", "revision", "completada"]


class TareaRepository:
    def __init__(self, db):
        self.db = db

    def insertar(self, t: TareaModel):
        return self.db.execute_procedure("sp_InsertTarea", *t.to_tuple())

    def actualizar(self, t: TareaModel):
        return self.db.execute_procedure("sp_UpdateTarea", *t.to_tuple_update())

    def eliminar(self, codigo: str):
        return self.db.execute_procedure("sp_DeleteTarea", codigo)

    def buscar(self, termino: str):
        return self.db.execute_procedure("sp_SearchTareas", termino)


# ─────────────────────────────────────────────────────────────

class AssetGraficoModel:
    def __init__(self, codigo=None, nombre=None, tipo=None,
                 descripcion=None, formato=None, resolucion=None,
                 artista_responsable=None, version_actual="1.0",
                 fecha_modificacion=None, requisitos_tecnicos=None,
                 estado_aprobacion="pendiente", codigo_videojuego=None,
                 imagen_path=None):
        self.codigo               = codigo
        self.nombre               = nombre
        self.tipo                 = tipo
        self.descripcion          = descripcion
        self.formato              = formato
        self.resolucion           = resolucion
        self.artista_responsable  = artista_responsable
        self.version_actual       = version_actual
        self.fecha_modificacion   = fecha_modificacion
        self.requisitos_tecnicos  = requisitos_tecnicos
        self.estado_aprobacion    = estado_aprobacion
        self.codigo_videojuego    = codigo_videojuego
        self.imagen_path          = imagen_path  # Atributo extra (no en DB)

    def to_tuple(self):
        return (self.codigo, self.nombre, self.tipo, self.descripcion,
                self.formato, self.resolucion, self.artista_responsable,
                self.version_actual, self.fecha_modificacion,
                self.requisitos_tecnicos, self.estado_aprobacion,
                self.codigo_videojuego)

    TIPOS    = ["personaje", "escenario", "objeto", "interfaz"]
    ESTADOS  = ["pendiente", "en revision", "aprobado", "rechazado"]


class AssetGraficoRepository:
    def __init__(self, db):
        self.db = db

    def insertar(self, a: AssetGraficoModel):
        return self.db.execute_procedure("sp_InsertAssetGrafico", *a.to_tuple())

    def actualizar(self, a: AssetGraficoModel):
        return self.db.execute_procedure("sp_UpdateAssetGrafico", *a.to_tuple())

    def eliminar(self, codigo: str):
        return self.db.execute_procedure("sp_DeleteAssetGrafico", codigo)

    def obtener_todos(self):
        return self.db.execute_procedure("sp_GetAllAssetsGraficos")

    def buscar(self, termino: str):
        return self.db.execute_procedure("sp_SearchAssetsGraficos", termino)
