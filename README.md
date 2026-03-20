# 🎮 GameDev Management System

Sistema de gestión para estudios de desarrollo de videojuegos.
Arquitectura **MVC + POO** con interfaz gráfica **Tkinter**.

---

## 📁 Estructura del Proyecto

```
gamedev/
├── main.py                        ← Punto de entrada
├── requirements.txt               ← Dependencias
│
├── config/
│   ├── __init__.py
│   ├── database.py                ← Conexión MySQL (DatabaseConnector)
│   └── settings.py                ← Temas, constantes, iconos
│
├── controllers/
│   ├── __init__.py
│   └── app_controller.py          ← Controlador principal (GameDevApp)
│
├── models/
│   ├── __init__.py
│   ├── videojuego_model.py        ← Modelo + Repositorio Videojuego
│   ├── miembro_model.py           ← Modelo + Repositorio MiembroEquipo
│   └── tarea_asset_model.py       ← Modelos Tarea y AssetGráfico
│
├── utils/
│   ├── __init__.py
│   ├── validators.py              ← Validaciones de campos
│   ├── exporters.py               ← Exportación Excel + PDF + filtros
│   ├── image_handler.py           ← Manejo de imágenes con Pillow
│   └── theme_manager.py           ← Gestión de temas claro/oscuro
│
└── views/
    ├── __init__.py
    ├── base_tab.py                ← Clase base con Treeview y CRUD
    ├── videojuego_tab.py          ← Pestaña Videojuegos + imagen portada
    ├── miembro_tab.py             ← Pestaña Miembros + foto perfil
    └── tarea_asset_tab.py         ← Pestañas Tareas y Assets Gráficos
```

---

## 🚀 Instalación

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Configurar base de datos
#    Ejecutar el archivo SQL en MySQL Workbench o terminal

# 3. Ajustar credenciales en config/settings.py
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "TU_CONTRASEÑA",
    "database": "gamedev"
}

# 4. Ejecutar la aplicación
python main.py
```

---

## ✅ Funcionalidades Implementadas

### Arquitectura
- ✅ Patrón **MVC** (Model-View-Controller)
- ✅ **POO** con clases base, herencia y encapsulamiento
- ✅ Estructura modular en 5 carpetas

### Interfaz (Tkinter)
- ✅ 4 formularios completos con ttk.Notebook
- ✅ **2 temas visuales** intercambiables (Claro / Oscuro)
- ✅ **Favicon** personalizado en todos los formularios
- ✅ **Iconografía** consistente con emojis unicode
- ✅ Barra de estado y toolbar
- ✅ Treeview con ordenamiento por columna (clic en encabezado)
- ✅ Filas alternadas en Treeview

### Base de Datos
- ✅ **MySQL** con stored procedures
- ✅ Operaciones **CRUD** completas (Insert, Update, Delete, Select)
- ✅ Búsqueda por texto en todas las pestañas

### Validaciones
- ✅ **Campos numéricos**: solo acepta dígitos (validate Entry)
- ✅ **Campos de fecha**: `tkcalendar.DateEntry` con calendario flotante
- ✅ **Longitud** mínima y máxima de texto
- ✅ **Email**: validación con expresión regular
- ✅ **Confirmación** antes de Actualizar y Eliminar
- ✅ Mensajes de error claros y específicos

### Exportación
- ✅ **Excel** (.xlsx) con openpyxl — encabezados, colores, autofit
- ✅ **PDF** (.pdf) con reportlab — portada, tabla estilizada, pie de página
- ✅ **Filtros de exportación**: por rango de fechas, estado/categoría
- ✅ Diálogo de configuración antes de exportar

### Imágenes (Pillow)
- ✅ Selección de imagen JPG/PNG/GIF con validación
- ✅ Thumbnail automático en formularios
- ✅ Validación de tamaño (máx. 5 MB)
- ✅ **Mínimo 2 formularios** con gestión de imágenes
  (Videojuegos → portada, Miembros → foto perfil, Assets → vista previa)

---

## 📦 Dependencias

| Librería | Uso |
|---|---|
| `mysql-connector-python` | Conexión MySQL |
| `openpyxl` | Exportación Excel |
| `reportlab` | Exportación PDF |
| `tkcalendar` | Selector de fechas con calendario |
| `Pillow` | Manejo de imágenes |

---

## 🗄️ Base de Datos

Tablas: `videojuego`, `miembro_equipo`, `miembro_proyecto`, `tarea`, `asset_grafico`

Stored Procedures incluidos para todas las operaciones CRUD y búsquedas.
