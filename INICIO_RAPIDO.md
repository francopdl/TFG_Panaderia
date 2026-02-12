"""
GUÍA RÁPIDA DE INICIO
Sistema de Gestión de Panadería v1.0
"""

# =============================================================================
# INICIO RÁPIDO - 5 MINUTOS
# =============================================================================

"""
1. DESCARGAR EL PROYECTO
   - Ubicación: c:\Users\franc\OneDrive\Desktop\Tareas Juanca\TFG

2. VERIFICAR PYTHON INSTALADO
   - Abrir Terminal/CMD en la carpeta del proyecto
   - python --version
   - Debe ser Python 3.7 o superior

3. EJECUTAR LA APLICACIÓN
   - python main.py
   
4. LOGIN (USUARIOS PRECARGADOS)
   Usuario: admin
   Contraseña: admin123
   
   O
   
   Usuario: vendedor
   Contraseña: vendedor123

5. EXPLORAR LA INTERFAZ
   - Menú superior: Acceso rápido a módulos
   - Menú lateral: Navegación entre paneles
   - Área central: Contenido dinámico
"""

# =============================================================================
# ESTRUCTURA MÍNIMA PARA EJECUTAR
# =============================================================================

"""
Tu carpeta TFG debe contener:

TFG/
├── main.py                          ✓ Punto de entrada
├── database/
│   ├── __init__.py                  ✓
│   ├── db_connection.py             ✓
│   └── db_init.py                   ✓
├── models/
│   ├── __init__.py                  ✓
│   ├── base_model.py                ✓
│   ├── usuario_model.py             ✓
│   ├── producto_model.py            ✓
│   └── venta_model.py               ✓
├── controllers/
│   ├── __init__.py                  ✓
│   ├── login_controller.py          ✓
│   └── venta_controller.py          ✓
├── views/
│   ├── __init__.py                  ✓
│   ├── login_window.py              ✓
│   └── main_window.py               ✓
└── config/
    ├── __init__.py                  ✓
    └── config.py                    ✓

Los archivos de documentación y ejemplos no son necesarios
para ejecutar, pero son útiles para entender el proyecto.
"""

# =============================================================================
# PROBLEMAS COMUNES Y SOLUCIONES
# =============================================================================

"""
PROBLEMA: "ModuleNotFoundError: No module named 'tkinter'"
SOLUCIÓN: Tkinter es parte de Python
  - En Windows, debería estar incluido
  - Si no: python -m pip install tk

PROBLEMA: "No such table: usuarios"
SOLUCIÓN: La BD no se inicializó
  - Elimina la carpeta 'data/' si existe
  - Ejecuta python main.py de nuevo
  - Debería crear la BD automáticamente

PROBLEMA: La ventana se ve muy pequeña o grande
SOLUCIÓN: Cambiar tamaño en main_window.py
  - Línea: self.ventana.geometry("1000x600")
  - Cambiar números (ancho x alto)

PROBLEMA: Los campos de texto se ven raros
SOLUCIÓN: Problema de fuentes en Windows
  - En vistas, cambiar:
    font=("Arial", 10)  →  font=("Helvetica", 10)

PROBLEMA: No puedo crear nuevos usuarios
SOLUCIÓN: Por ahora solo existen usuarios por defecto
  - Admin / admin123
  - Vendedor / vendedor123
  - Feature de creación en desarrollo
"""

# =============================================================================
# PRÓXIMOS PASOS - QMorning HACER DESPUÉS DE ESTO
# =============================================================================

"""
FASES DE DESARROLLO RECOMENDADAS:

FASE 1 - INTERFAZ DE VENTAS (TPV) ✓ INICIADO
  [ ] Tabla de productos con búsqueda
  [ ] Carrito de compras interactivo
  [ ] Cálculo automático de totales
  [ ] Impresión de tickets
  Archivos a editar: views/main_window.py

FASE 2 - GESTIÓN DE PRODUCTOS
  [ ] CRUD completo de productos
  [ ] Importar lista desde archivo
  [ ] Alertas de bajo stock
  [ ] Historial de movimientos
  Nuevos archivos: models/stock_movement_model.py, controllers/stock_controller.py

FASE 3 - MATERIA PRIMA Y PRODUCCIÓN
  [ ] CRUD de materia prima
  [ ] Gestión de recetas
  [ ] Interfaz de producción
  [ ] Cálculo automático de insumos
  Nuevos modelos: recipes_model.py, raw_material_model.py

FASE 4 - DISTRIBUCIÓN
  [ ] Registro de entregas
  [ ] Seguimiento de estado
  [ ] Reportes de distribución
  Nuevos modelos: distribution_model.py

FASE 5 - REPORTES Y ANÁLISIS
  [ ] Reportes de ventas por fecha
  [ ] Estadísticas de productos
  [ ] Gráficos de tendencias
  [ ] Exportar a PDF/Excel
  Nuevos modelos: reports_model.py

FASE 6 - ADMINISTRACIÓN
  [ ] Gestión completa de usuarios
  [ ] Auditoría de cambios
  [ ] Backups automáticos
  [ ] Configuración del sistema
"""

# =============================================================================
# ATAJOS Y TRUCOS
# =============================================================================

"""
EN LA APLICACIÓN:
- Presiona ENTER en login para iniciar sesión rápidamente
- Usa Menú Superior para acceso rápido
- Usa Menú Lateral para navegación entre módulos
- "Cerrar Sesión" en Ayuda para cambiar usuario

EN DESARROLLO:
Editar modelos:
  models/usuario_model.py      - Agregar métodos para usuarios
  models/producto_model.py     - Agregar métodos para productos
  models/venta_model.py        - Agregar métodos para ventas

Editar vistas:
  views/main_window.py         - Agregar nuevos paneles

Agregar controladores:
  1. Crear archivo en controllers/nuevo_controller.py
  2. Importar en controllers/__init__.py
  3. Usar en views

Agregar tablas a BD:
  1. Editar database/db_init.py
  2. Agregar cursor.execute('''CREATE TABLE...''')
  3. Crear modelo correspondiente
"""

# =============================================================================
# RECURSOS ÚTILES
# =============================================================================

"""
DOCUMENTACIÓN:
- Python: https://docs.python.org/3/
- Tkinter: https://docs.python.org/3/library/tkinter.html
- SQLite: https://docs.python.org/3/library/sqlite3.html

HERRAMIENTAS RECOMENDADAS:
- Visual Studio Code (IDE)
  - Extension: Python
  - Extension: SQLite
- SQLiteStudio: Visor gráfico de BD
- DB Browser for SQLite: Otra opción para ver BD

LÍNEAS ÚTILES PARA DEBUGGING:
Inspeccionar BD:
  sqlite3 data/panaderia.db
  > SELECT * FROM usuarios;
  > SELECT * FROM productos WHERE stock < stock_minimo;
  > SELECT * FROM ventas ORDER BY fecha_venta DESC LIMIT 5;

Ver logs en consola:
  python main.py
  (Los prints mostrarán ✓ para éxito y ✗ para errores)
"""

# =============================================================================
# CHECKLISTS
# =============================================================================

"""
CHECKLIST ANTES DE EJECUTAR:
[ ] Python 3.7+ instalado
[ ] Carpeta TFG existe con todos los archivos
[ ] Terminal abierta en carpeta TFG
[ ] Sin errores de sintaxis (python -m py_compile main.py)

CHECKLIST DESPUÉS DE EJECUTAR:
[ ] BD creada en data/panaderia.db
[ ] Ventana de login aparece
[ ] Puedo iniciar sesión con admin/admin123
[ ] Ventana principal se abre después del login
[ ] Puedo cerrar sesión
[ ] Puedo cerrar la aplicación sin errores

CHECKLIST ANTES DE HACER CAMBIOS:
[ ] Entiendo el flujo MVC de la aplicación
[ ] Sé qué archivo debo editar
[ ] Tengo backup de cambios anteriores
[ ] He leído la guía de desarrollo (DESARROLLO.md)
"""

# =============================================================================

if __name__ == '__main__':
    print("Esta es la guía rápida de inicio.")
    print("Lee el README.md para documentación más completa.")
    print("\n¡Ejecuta: python main.py para comenzar!")
