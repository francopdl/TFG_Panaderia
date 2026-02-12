"""
ESTRUCTURA DEL PROYECTO - Descripción de archivos y carpetas
"""

# =============================================================================
# ARCHIVOS RAÍZ
# =============================================================================

"""
main.py
  ├─ Punto de entrada principal de la aplicación
  ├─ Inicializa la base de datos
  ├─ Muestra ventana de login
  └─ Abre ventana principal si autenticación exitosa

EJEMPLOS.py
  ├─ Ejemplos prácticos de uso de modelos y controladores
  ├─ Útil para entender cómo usar el sistema
  └─ Descomenta ejemplos para probar funcionalidades

DESARROLLO.md
  ├─ Guía completa para desarrolladores
  ├─ Patrones y convenciones del proyecto
  ├─ Instrucciones para agregar nuevas características
  └─ Recursos y mejores prácticas

README.md
  ├─ Documentación general del proyecto
  ├─ Instrucciones de instalación y uso
  ├─ Descripción de características
  └─ Información sobre la arquitectura

requirements.txt
  ├─ Dependencias del proyecto
  ├─ Actualmente solo documenta Python estándar
  └─ Lugar para agregar nuevas librerías externas

.gitignore
  └─ Archivos a ignorar en Git (BD local, caché, entornos virtuales)
"""

# =============================================================================
# CARPETA: database/
# =============================================================================

"""
database/
├── __init__.py
│   └─ Exporta DatabaseConnection para facilitar importación
│
├── db_connection.py
│   ├─ Clase DatabaseConnection (Singleton)
│   ├─ Maneja conexión a SQLite
│   ├─ Métodos: get_connection(), execute_query(), execute_update()
│   ├─ Auto conecta si no existe conexión
│   └─ Soporta row factory para acceso por nombre de columna
│
└── db_init.py
    ├─ Función create_schema(): Crea todas las tablas
    ├─ Función insert_default_users(): Agrega usuarios de prueba
    ├─ Función initialize_database(): Executa ambas
    ├─ Tablas creadas:
    │   ├─ usuarios
    │   ├─ productos
    │   ├─ materia_prima
    │   ├─ recetas
    │   ├─ receta_ingredientes
    │   ├─ produccion
    │   ├─ ventas
    │   ├─ detalle_ventas
    │   ├─ distribuciones
    │   ├─ detalle_distribuciones
    │   └─ movimientos_stock
    └─ Usuarios por defecto:
        ├─ admin / admin123 (Administrador)
        └─ vendedor / vendedor123 (Vendedor)
"""

# =============================================================================
# CARPETA: models/
# =============================================================================

"""
models/
├── __init__.py
│   └─ Exporta todos los modelos para facilitar importación
│
├── base_model.py
│   ├─ Clase BaseModel (clase padre)
│   ├─ Métodos:
│   │   ├─ query(sql, params): Ejecuta SELECT
│   │   └─ execute(sql, params): Ejecuta INSERT/UPDATE/DELETE
│   └─ Conecta automáticamente a DatabaseConnection
│
├── usuario_model.py
│   ├─ Clase UsuarioModel(BaseModel)
│   ├─ Métodos CRUD:
│   │   ├─ obtener_usuario_por_nombre(nombre)
│   │   ├─ obtener_usuario_por_id(id)
│   │   ├─ obtener_todos_usuarios()
│   │   ├─ crear_usuario(nombre_usuario, contraseña, ...)
│   │   ├─ actualizar_usuario(usuario_id, ...)
│   │   ├─ desactivar_usuario(usuario_id)
│   │   └─ cambiar_contraseña(usuario_id, nueva_pwd)
│   └─ Método especial:
│       └─ verificar_credenciales(nombre, pwd): Para login
│
├── producto_model.py
│   ├─ Clase ProductoModel(BaseModel)
│   ├─ Métodos CRUD:
│   │   ├─ obtener_todos_productos()
│   │   ├─ obtener_producto_por_id(id)
│   │   ├─ obtener_productos_por_categoria(categoria)
│   │   ├─ crear_producto(...)
│   │   ├─ actualizar_producto(...)
│   │   ├─ actualizar_stock(producto_id, cantidad)
│   │   └─ desactivar_producto(id)
│   └─ Método especial:
│       └─ obtener_productos_bajo_stock(): Alerta
│
└── venta_model.py
    ├─ Clase VentaModel(BaseModel)
    ├─ Métodos CRUD:
    │   ├─ crear_venta(numero_ticket, usuario_id, ...)
    │   ├─ agregar_detalle_venta(venta_id, producto_id, ...)
    │   ├─ obtener_venta_por_id(id)
    │   ├─ obtener_detalles_venta(venta_id)
    │   ├─ obtener_ventas_por_fecha(inicio, fin)
    │   ├─ obtener_ventas_por_usuario(usuario_id)
    │   └─ obtener_todas_ventas()
    └─ Método especial:
        └─ generador_numero_ticket(): Crea número único
"""

# =============================================================================
# CARPETA: controllers/
# =============================================================================

"""
controllers/
├── __init__.py
│   └─ Exporta todos los controladores para facilitar importación
│
├── login_controller.py
│   ├─ Clase LoginController
│   ├─ Maneja autenticación y sesiones
│   ├─ Atributos:
│   │   └─ usuario_actual: Usuario logueado
│   ├─ Métodos:
│   │   ├─ autenticar(usuario, pwd): Realiza login
│   │   ├─ cerrar_sesion(): Cierra sesión
│   │   ├─ obtener_usuario_actual(): Retorna usuario actual
│   │   ├─ es_administrador(): Valida rol
│   │   ├─ es_vendedor(): Valida rol
│   │   └─ tiene_acceso_a(modulo): Valida acceso
│   └─ Roles soportados:
│       ├─ Administrador: Acceso a todos los módulos
│       └─ Vendedor: Acceso solo a ventas
│
└── venta_controller.py
    ├─ Clase VentaController
    ├─ Maneja lógica de ventas (TPV)
    ├─ Atributos:
    │   ├─ usuario_id: ID del vendedor
    │   ├─ venta_temporal: Venta en curso
    │   └─ items_temporales: Productos en venta
    ├─ Métodos principales:
    │   ├─ crear_nueva_venta(): Inicia venta
    │   ├─ agregar_producto_a_venta(id, cant): Agrega producto
    │   ├─ quitar_producto_de_venta(indice): Quita producto
    │   ├─ modificar_cantidad_producto(indice, cantidad)
    │   ├─ aplicar_descuento(monto): Descuento manual
    │   ├─ confirmar_venta(observaciones): Guarda venta
    │   └─ cancelar_venta(): Cancela venta
    └─ Validaciones automáticas:
        ├─ Stock disponible
        ├─ Existencia de productos
        └─ Consistencia de datos
"""

# =============================================================================
# CARPETA: views/
# =============================================================================

"""
views/
├── __init__.py
│   └─ Exporta todas las vistas para facilitar importación
│
├── login_window.py
│   ├─ Clase LoginWindow
│   ├─ Creada con Tkinter
│   ├─ Características:
│   │   ├─ Campo usuario y contraseña
│   │   ├─ Botones Aceptar/Cancelar
│   │   ├─ Información de usuarios de prueba
│   │   ├─ Validación de campos
│   │   └─ Enter para aceptar
│   ├─ Métodos:
│   │   ├─ obtener_resultado(): Retorna usuario autenticado
│   │   └─ obtener_controlador(): Retorna LoginController
│   └─ Modal o ventana principal según parámetros
│
└── main_window.py
    ├─ Clase MainWindow
    ├─ Ventana principal después del login
    ├─ Estructura:
    │   ├─ Barra de menú superior (Archivo, Operaciones, Ventas, Administración, Ayuda)
    │   ├─ Panel inferior con usuario y rol actual
    │   ├─ Menú lateral con botones de navegación
    │   └─ Área central para contenido dinámico
    ├─ Paneles implementados (placeholders):
    │   ├─ inicio: Bienvenida
    │   ├─ ventas: TPV
    │   ├─ stock: Gestión de productos
    │   ├─ materia_prima: Gestión de insumos
    │   ├─ produccion: Fabricación
    │   ├─ distribucion: Entregas
    │   ├─ usuarios: Admin de usuarios
    │   └─ reportes: Reportes
    ├─ Métodos:
    │   ├─ _cargar_panel(nombre): Carga panel específico
    │   ├─ _crear_menu(): Crea menú superior
    │   └─ Diversos _panel_*(): Contenido de cada panel
    └─ Control de acceso basado en rol del usuario
"""

# =============================================================================
# CARPETA: config/
# =============================================================================

"""
config/
├── __init__.py
│   └─ Exporta configuración general
│
└── config.py
    ├─ Constantes del proyecto
    ├─ Configuración de base de datos:
    │   ├─ DB_NAME, DB_PATH, PROJECT_ROOT
    │   └─ Rutas de directorios
    ├─ Configuración de interfaz:
    │   ├─ WINDOW_TITLE, DEFAULT_FONT, FONT_TITLE
    │   └─ Parámetros visuales
    ├─ Roles de usuario:
    │   ├─ ROLES: Diccionario con roles y módulos
    │   └─ Permisos por rol
    ├─ Enumeraciones:
    │   ├─ CATEGORIAS_PRODUCTOS
    │   ├─ TIPOS_MATERIA_PRIMA
    │   ├─ ESTADOS_DISTRIBUCION
    │   └─ TIPOS_MOVIMIENTO
    └─ Información del proyecto:
        ├─ VERSION, APP_NAME
        └─ Metadatos
"""

# =============================================================================
# CARPETA: assets/
# =============================================================================

"""
assets/
├─ Carpeta para recursos (imágenes, iconos, etc.)
├─ Estructura sugerida:
│   ├─ images/
│   │   ├─ logo.png
│   │   ├─ icons/
│   │   │   ├─ venta.png
│   │   │   ├─ stock.png
│   │   │   ├─ usuario.png
│   │   │   └─ ...
│   │   └─ background.png
│   └─ fonts/
│       └─ fuente_personalizada.ttf
└─ Uso en código:
    from config import PROJECT_ROOT
    logo_path = PROJECT_ROOT / 'assets' / 'images' / 'logo.png'
    imagen = tk.PhotoImage(file=logo_path)
"""

# =============================================================================
# CARPETA: data/
# =============================================================================

"""
data/
└─ panaderia.db (se crea automáticamente)
   ├─ Base de datos SQLite
   ├─ Contiene todas las tablas
   ├─ Ubicada en carpeta ignorada por Git
   ├─ Creada por db_init.py al iniciar
   └─ Puede ser reemplazada para resetear datos
"""

# =============================================================================
# ESTADÍSTICAS DEL PROYECTO
# =============================================================================

"""
LÍNEAS DE CÓDIGO POR COMPONENTE:

database/
  db_connection.py      ~80 líneas
  db_init.py           ~200 líneas
  Total:               ~280 líneas

models/
  base_model.py        ~30 líneas
  usuario_model.py     ~80 líneas
  producto_model.py    ~90 líneas
  venta_model.py       ~80 líneas
  Total:               ~280 líneas

controllers/
  login_controller.py   ~50 líneas
  venta_controller.py  ~160 líneas
  Total:               ~210 líneas

views/
  login_window.py      ~130 líneas
  main_window.py       ~300 líneas
  Total:               ~430 líneas

config/
  config.py            ~50 líneas
  Total:               ~50 líneas

TOTAL APROXIMADO: ~1,250 líneas de código funcional
(sin contar documentación y espacios en blanco)

PROPÓSITO MÍNIMO INICIAL:
✓ Base de datos estructurada
✓ Sistema de login con roles
✓ Modelos de acceso a datos con CRUD
✓ Controladores de lógica de negocio
✓ Interfaz gráfica básica con Tkinter
✓ TPV (funcionalidad core)
"""

# =============================================================================

if __name__ == '__main__':
    print("Lee esta guía para entender la estructura del proyecto.")
    print("Cada archivo y carpeta tiene un propósito específico en la arquitectura MVC.")
