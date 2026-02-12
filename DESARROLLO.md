"""
GUÍA DE DESARROLLO - Sistema de Gestión de Panadería

Este documento proporciona orientación para desarrolladores que deseen
contribuir o extender el sistema.
"""

# =============================================================================
# 1. ARQUITECTURA DEL PROYECTO
# =============================================================================

"""
El proyecto sigue una arquitectura MVC (Model-View-Controller) con separación clara:

┌─────────────────────────────────────────────────────────┐
│                  CAPA PRESENTACIÓN (Views)              │
│  - LoginWindow: Interfaz de autenticación               │
│  - MainWindow: Ventana principal con menú               │
│  - Vistas específicas por módulo (en desarrollo)        │
└──────────────────────┬──────────────────────────────────┘
                       │ interact
┌──────────────────────▼──────────────────────────────────┐
│              CAPA DE NEGOCIO (Controllers)              │
│  - LoginController: Gestiona sesiones                   │
│  - VentaController: Lógica de TPV                       │
│  - Otros controladores (en desarrollo)                  │
└──────────────────────┬──────────────────────────────────┘
                       │ usa
┌──────────────────────▼──────────────────────────────────┐
│                CAPA DE DATOS (Models)                   │
│  - BaseModel: Clase padre                               │
│  - UsuarioModel: Acceso a usuarios                      │
│  - ProductoModel: Acceso a productos                    │
│  - VentaModel: Acceso a ventas                          │
│  - Otros modelos (en desarrollo)                        │
└──────────────────────┬──────────────────────────────────┘
                       │ accede
┌──────────────────────▼──────────────────────────────────┐
│           CAPA DE PERSISTENCIA (Database)               │
│  - DatabaseConnection: Conexión SQLite                  │
│  - db_init: Inicialización de esquema                   │
└─────────────────────────────────────────────────────────┘
"""

# =============================================================================
# 2. PATRONES Y CONVENCIONES
# =============================================================================

"""
CONVENCIONES DE CÓDIGO:

1. Nombres:
   - Clases: PascalCase (ejemplo: LoginWindow)
   - Funciones/métodos: snake_case (ejemplo: crear_usuario)
   - Constantes: UPPER_SNAKE_CASE (ejemplo: DB_PATH)
   - Variables privadas: _snake_case (ejemplo: _conexion)

2. Documentación:
   - Usar docstrings para módulos, clases y funciones
   - Documentar parámetros y valores de retorno
   - Ejemplo:
   
   def crear_usuario(self, nombre_usuario, contraseña):
       '''
       Crea un nuevo usuario en el sistema.
       
       Args:
           nombre_usuario (str): Nombre único del usuario
           contraseña (str): Contraseña del usuario
       
       Returns:
           int: ID del usuario creado o None si hay error
       '''

3. Estructura de métodos:
   - Validación de entrada
   - Procesamiento lógico
   - Manejo de errores con try/except
   - Retorno de resultados
   - Logging de operaciones importantes

4. Tests:
   - Crear unittests para modelos
   - Usar assert para validaciones en desarrollo
   - Documentar casos de prueba
"""

# =============================================================================
# 3. CÓMO AGREGAR UN NUEVO MODELO
# =============================================================================

"""
Para agregar un nuevo modelo (ejemplo: MateriaPrimaModel):

1. Crear archivo en models/materia_prima_model.py:

    from .base_model import BaseModel
    
    class MateriaPrimaModel(BaseModel):
        '''Modelo para gestionar materia prima'''
        
        def obtener_todos(self):
            sql = 'SELECT * FROM materia_prima WHERE activo = 1'
            return self.query(sql)

2. Actualizar models/__init__.py:

    from .materia_prima_model import MateriaPrimaModel
    __all__ = [..., 'MateriaPrimaModel']

3. Usar en controllers/controllers como:

    from models import MateriaPrimaModel
    mp_model = MateriaPrimaModel()
    items = mp_model.obtener_todos()
"""

# =============================================================================
# 4. CÓMO AGREGAR UN NUEVO CONTROLADOR
# =============================================================================

"""
Para agregar un nuevo controlador (ejemplo: ProduccionController):

1. Crear archivo en controllers/produccion_controller.py:

    from models import ProductoModel, MateriaPrimaModel, RecetaModel
    
    class ProduccionController:
        '''Controlador para la módulo de producción'''
        
        def __init__(self):
            self.producto_model = ProductoModel()
            self.materia_prima_model = MateriaPrimaModel()
            self.receta_model = RecetaModel()
        
        def fabricar_producto(self, receta_id, cantidad):
            # Tu lógica aquí
            pass

2. Actualizar controllers/__init__.py:

    from .produccion_controller import ProduccionController
    __all__ = [..., 'ProduccionController']

3. Usar en vistas como:

    from controllers import ProduccionController
    produccion_controller = ProduccionController()
"""

# =============================================================================
# 5. CÓMO AGREGAR UNA NUEVA VISTA
# =============================================================================

"""
Para agregar una nueva vista (ejemplo: VentasWindow):

1. Crear archivo en views/ventas_window.py:

    import tkinter as tk
    from tkinter import ttk, messagebox
    
    class VentasWindow:
        '''Ventana principal del módulo de ventas'''
        
        def __init__(self, parent, venta_controller):
            self.venta_controller = venta_controller
            # Crear interfaz Tkinter aquí

2. Actualizar views/__init__.py:

    from .ventas_window import VentasWindow
    __all__ = [..., 'VentasWindow']

3. Usar en MainWindow:

    from views import VentasWindow
    
    def mostrar_ventas(self):
        ventana = VentasWindow(self.ventana, self.venta_controller)

PATRONES RECOMENDADOS PARA VISTAS:
- Usar ttk para widgets mejorados
- Organizar layout con frames
- Implementar validaciones en la vista
- Usar messagebox para feedback al usuario
- Separar lógica de presentación
"""

# =============================================================================
# 6. FLUJO DE DATOS
# =============================================================================

"""
EJEMPLO: Crear una venta

1. Usuario interactúa en Vista (VentasWindow):
   - Selecciona productos
   - Ingresa cantidad
   - Click en "Confirmar"

2. Vista llama al Controlador:
   venta_controller.agregar_producto_a_venta(producto_id=1, cantidad=2)

3. Controlador procesa lógica:
   - Obtiene datos del producto via ProductoModel
   - Valida stock disponible
   - Agrega a venta temporal

4. Si se confirma, Controlador guarda:
   - Llama VentaModel.crear_venta()
   - Llama VentaModel.agregar_detalle_venta() para cada item
   - Actualiza stock con ProductoModel.actualizar_stock()
   - Registra movimiento en MovimientosModel

5. Vista se actualiza:
   - Muestra confirmación
   - Imprime ticket
   - Limpia formulario
"""

# =============================================================================
# 7. MANEJO DE ERRORES
# =============================================================================

"""
PATRONES RECOMENDADOS:

def crear_usuario(self, nombre_usuario, contraseña):
    try:
        # Validación
        if not nombre_usuario or len(nombre_usuario) < 3:
            print("✗ Nombre de usuario inválido")
            return None
        
        # Procesamiento
        sql = 'INSERT INTO usuarios ...'
        usuario_id = self.execute(sql, params)
        
        # Feedback
        print(f"✓ Usuario {usuario_id} creado exitosamente")
        return usuario_id
        
    except sqlite3.IntegrityError:
        print(f"✗ El usuario {nombre_usuario} ya existe")
        return None
    except Exception as e:
        print(f"✗ Error inesperado: {e}")
        return None

REGLAS:
- Siempre validar entrada del usuario
- Capturar excepciones específicas primero
- Proporcionar mensajes de error claros
- Usar prints o logging para debug
- Retornar None o False en caso de error
"""

# =============================================================================
# 8. PRUEBAS Y DEBUGGING
# =============================================================================

"""
CÓMO PROBAR EL SISTEMA:

1. Pruebas unitarias de modelos:
   cd tests/
   python -m unittest test_models.py

2. Pruebas de integración:
   python EJEMPLOS.py
   (Descomenta los ejemplos a probar)

3. Debugging interactivo:
   python
   >>> from models import UsuarioModel
   >>> um = UsuarioModel()
   >>> usuario = um.obtener_usuario_por_nombre('admin')
   >>> print(usuario)

4. Inspeccionar base de datos:
   sqlite3 data/panaderia.db
   sqlite> SELECT * FROM usuarios;
   sqlite> .tables

5. Ver logs en consola:
   - El sistema imprime operaciones con ✓ y ✗
   - Ejecuta main.py en terminal para ver logs
"""

# =============================================================================
# 9. PRÓXIMAS CARACTERÍSTICAS A IMPLEMENTAR
# =============================================================================

"""
ORDEN RECOMENDADO DE DESARROLLO:

FASE 2 - TPV Completo:
- [ ] Interfaz gráfica completa de ventas
- [ ] Tabla con productos y precios
- [ ] Carrito de compras interactivo
- [ ] Búsqueda rápida de productos
- [ ] Aplicación de descuentos
- [ ] Impresión de ticket

FASE 3 - Gestión de Stock:
- [ ] Vista de productos con tabla
- [ ] Agregar/editar/eliminar productos
- [ ] Importar listado de productos
- [ ] Alertas de bajo stock
- [ ] Historial de movimientos

FASE 4 - Materia Prima y Producción:
- [ ] Vista de materia prima
- [ ] Gestión de recetas
- [ ] Interfaz de producción
- [ ] Cálculo automático de materia prima
- [ ] Reportes de producción

FASE 5 - Distribución y Reportes:
- [ ] Módulo de distribución
- [ ] Sistema de reportes
- [ ] Exportación a Excel/PDF
- [ ] Gráficos de ventas

FASE 6 - Mejoras y Mantenimiento:
- [ ] Tests unitarios completos
- [ ] Optimización de BD
- [ ] Backup automático
- [ ] Interfaz mejorada
- [ ] Documentación de usuario
"""

# =============================================================================
# 10. RECURSOS ÚTILES
# =============================================================================

"""
DOCUMENTACIÓN:
- Python: https://docs.python.org/3/
- Tkinter: https://docs.python.org/3/library/tkinter.html
- SQLite3: https://docs.python.org/3/library/sqlite3.html

HERRAMIENTAS:
- SQLite Browser: https://sqlitebrowser.org/
- Visual Studio Code con Python Extension
- Git para control de versiones

GIT WORKFLOW:
git clone <repo>
git checkout -b feature/nombre-feature
# Hacer cambios
git add .
git commit -m "Descripción clara del cambio"
git push origin feature/nombre-feature
# Crear Pull Request

ESTÁNDARES DE COMMIT:
- feat: Nueva característica
- fix: Solución de bug
- docs: Cambios en documentación
- style: Cambios de formato
- refactor: Refactorización sin cambiar funcionalidad
- test: Agregar tests
- chore: Cambios en herramientas/configuración
"""

# =============================================================================

if __name__ == '__main__':
    print("Esta es una guía de desarrollo. Consulta para")
    print("entender la arquitectura y patrones del proyecto.")
