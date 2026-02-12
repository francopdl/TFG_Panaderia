"""
Configuración del proyecto
"""
import sys
from pathlib import Path

# Directorio base del proyecto
PROJECT_ROOT = Path(__file__).parent

# Versión de la aplicación
VERSION = "1.0"

# Nombre de la aplicación
APP_NAME = "Sistema de Gestión de Panadería"

# Configuración de base de datos
DB_NAME = "panaderia.db"
DB_PATH = PROJECT_ROOT / "data" / DB_NAME

# Configuración de la interfaz
WINDOW_TITLE = APP_NAME
DEFAULT_FONT = ("Arial", 10)
FONT_TITLE = ("Arial", 12, "bold")

# Roles de usuario
ROLES = {
    'administrador': {
        'nombre': 'Administrador',
        'modulos': ['ventas', 'stock', 'produccion', 'distribucion', 'administracion']
    },
    'vendedor': {
        'nombre': 'Vendedor',
        'modulos': ['ventas']
    }
}

# Categorías de productos
CATEGORIAS_PRODUCTOS = ['Pan', 'Bollería', 'Bebidas', 'Otros']

# Tipos de materia prima
TIPOS_MATERIA_PRIMA = ['Harina', 'Levadura', 'Sal', 'Aceite', 'Azúcar', 'Huevos', 'Mantequilla', 'Otros']

# Estados de distribución
ESTADOS_DISTRIBUCION = ['Pendiente', 'En ruta', 'Entregado', 'Cancelado']

# Tipos de movimiento de stock
TIPOS_MOVIMIENTO = ['Entrada', 'Salida', 'Ajuste']
