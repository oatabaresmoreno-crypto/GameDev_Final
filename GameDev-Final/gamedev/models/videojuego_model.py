"""
models/videojuego_model.py
Modelo de datos para la entidad Videojuego.
Encapsula todas las operaciones CRUD a través de stored procedures.
"""


class VideojuegoModel:
    """Modelo POO para la entidad Videojuego."""

    # Atributos de instancia
    def __init__(self, codigo=None, titulo=None, genero=None,
                 plataformas=None, clasificacion_tipo=None,
                 clasificacion_valor=None, fecha_inicio=None,
                 fecha_lanzamiento=None, presupuesto=None,
                 motor_grafico=None, equipo_desarrollo=None,
                 estado="en desarrollo"):
        self.codigo             = codigo
        self.titulo             = titulo
        self.genero             = genero
        self.plataformas        = plataformas
        self.clasificacion_tipo  = clasificacion_tipo
        self.clasificacion_valor = clasificacion_valor
        self.fecha_inicio       = fecha_inicio
        self.fecha_lanzamiento  = fecha_lanzamiento
        self.presupuesto        = presupuesto
        self.motor_grafico      = motor_grafico
        self.equipo_desarrollo  = equipo_desarrollo
        self.estado             = estado

    def to_tuple(self):
        """Convierte el modelo a tupla para pasar a stored procedures."""
        return (
            self.codigo, self.titulo, self.genero, self.plataformas,
            self.clasificacion_tipo, self.clasificacion_valor,
            self.fecha_inicio, self.fecha_lanzamiento,
            self.presupuesto, self.motor_grafico,
            self.equipo_desarrollo, self.estado
        )

    @classmethod
    def from_row(cls, row):
        """Crea una instancia desde una fila de la base de datos."""
        return cls(*row[:12])

    # ── Constantes de dominio ────────────────────────────────
    GENEROS     = ["accion", "aventura", "estrategia", "rol"]
    PLATAFORMAS = ["PC", "Consolas", "Moviles"]
    CLAS_TIPOS  = ["ESRB", "PEGI"]
    ESTADOS     = ["pre-produccion", "en desarrollo", "beta", "lanzado", "cancelado"]


class VideojuegoRepository:
    """Repositorio que gestiona el acceso a datos de Videojuego."""

    def __init__(self, db):
        self.db = db

    def insertar(self, modelo: VideojuegoModel):
        return self.db.execute_procedure("sp_InsertVideojuego", *modelo.to_tuple())

    def actualizar(self, modelo: VideojuegoModel):
        return self.db.execute_procedure("sp_UpdateVideojuego", *modelo.to_tuple())

    def eliminar(self, codigo: str):
        return self.db.execute_procedure("sp_DeleteVideojuego", codigo)

    def obtener_todos(self):
        return self.db.execute_procedure("sp_GetAllVideojuegos")

    def buscar(self, termino: str):
        return self.db.execute_procedure("sp_SearchVideojuegos", termino)

    def obtener_combo(self):
        return self.db.execute_procedure("sp_GetVideojuegosCombo")
