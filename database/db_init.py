"""
Inicialización del esquema de la base de datos
Crea todas las tablas necesarias para el gestor de panadería
"""
from .db_connection import DatabaseConnection

def create_schema():
    """Crea el esquema completo de la base de datos"""
    db = DatabaseConnection()
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        # Tabla de Usuarios (Login)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre_usuario TEXT UNIQUE NOT NULL,
                contraseña TEXT NOT NULL,
                nombre_completo TEXT NOT NULL,
                email TEXT,
                rol TEXT NOT NULL CHECK(rol IN ('Administrador', 'Vendedor')),
                activo INTEGER DEFAULT 1,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                fecha_modificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de Productos Vendidos (Pan, Bollería, Bebidas, etc)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE NOT NULL,
                descripcion TEXT,
                categoria TEXT NOT NULL CHECK(categoria IN ('Pan', 'Bollería', 'Bebidas', 'Otros')),
                precio REAL NOT NULL,
                stock INTEGER NOT NULL DEFAULT 0,
                stock_minimo INTEGER DEFAULT 5,
                activo INTEGER DEFAULT 1,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                fecha_modificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de Materia Prima
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS materia_prima (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE NOT NULL,
                descripcion TEXT,
                tipo TEXT NOT NULL CHECK(tipo IN ('Harina', 'Levadura', 'Sal', 'Aceite', 'Azúcar', 'Huevos', 'Mantequilla', 'Otros')),
                unidad_medida TEXT NOT NULL,
                stock REAL NOT NULL DEFAULT 0,
                stock_minimo REAL DEFAULT 10,
                precio_unitario REAL,
                proveedor TEXT,
                activo INTEGER DEFAULT 1,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                fecha_modificacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de Recetas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS recetas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE NOT NULL,
                descripcion TEXT,
                producto_id INTEGER NOT NULL,
                rendimiento INTEGER NOT NULL,
                activo INTEGER DEFAULT 1,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(producto_id) REFERENCES productos(id)
            )
        ''')
        
        # Tabla de Ingredientes en Recetas (Relación Muchos a Muchos)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS receta_ingredientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                receta_id INTEGER NOT NULL,
                materia_prima_id INTEGER NOT NULL,
                cantidad REAL NOT NULL,
                FOREIGN KEY(receta_id) REFERENCES recetas(id),
                FOREIGN KEY(materia_prima_id) REFERENCES materia_prima(id),
                UNIQUE(receta_id, materia_prima_id)
            )
        ''')
        
        # Tabla de Producción
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS produccion (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                receta_id INTEGER NOT NULL,
                cantidad_producida INTEGER NOT NULL,
                usuario_id INTEGER NOT NULL,
                fecha_produccion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                notas TEXT,
                activa INTEGER DEFAULT 1,
                FOREIGN KEY(receta_id) REFERENCES recetas(id),
                FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
            )
        ''')
        
        # Tabla de Ventas (Tickets)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero_ticket TEXT UNIQUE NOT NULL,
                usuario_id INTEGER NOT NULL,
                fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                total REAL NOT NULL,
                descuento REAL DEFAULT 0,
                pagado INTEGER DEFAULT 1,
                observaciones TEXT,
                FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
            )
        ''')
        
        # Tabla de Detalle de Ventas (Líneas del Ticket)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS detalle_ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                venta_id INTEGER NOT NULL,
                producto_id INTEGER NOT NULL,
                cantidad INTEGER NOT NULL,
                precio_unitario REAL NOT NULL,
                subtotal REAL NOT NULL,
                FOREIGN KEY(venta_id) REFERENCES ventas(id),
                FOREIGN KEY(producto_id) REFERENCES productos(id)
            )
        ''')
        
        # Tabla de Distribución (Entregas)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS distribuciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero_entrega TEXT UNIQUE NOT NULL,
                cliente TEXT NOT NULL,
                direccion TEXT,
                fecha_entrega TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                usuario_id INTEGER NOT NULL,
                estado TEXT DEFAULT 'Pendiente' CHECK(estado IN ('Pendiente', 'En ruta', 'Entregado', 'Cancelado')),
                observaciones TEXT,
                FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
            )
        ''')
        
        # Tabla de Productos en Distribución
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS detalle_distribuciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                distribucion_id INTEGER NOT NULL,
                producto_id INTEGER NOT NULL,
                cantidad INTEGER NOT NULL,
                FOREIGN KEY(distribucion_id) REFERENCES distribuciones(id),
                FOREIGN KEY(producto_id) REFERENCES productos(id)
            )
        ''')
        
        # Tabla de Movimientos de Stock
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS movimientos_stock (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                producto_id INTEGER,
                materia_prima_id INTEGER,
                tipo_movimiento TEXT NOT NULL CHECK(tipo_movimiento IN ('Entrada', 'Salida', 'Ajuste')),
                cantidad REAL NOT NULL,
                referencia TEXT,
                usuario_id INTEGER,
                fecha_movimiento TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                notas TEXT,
                FOREIGN KEY(producto_id) REFERENCES productos(id),
                FOREIGN KEY(materia_prima_id) REFERENCES materia_prima(id),
                FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
            )
        ''')
        
        conn.commit()
        print("✓ Esquema de base de datos creado exitosamente")
        return True
        
    except Exception as e:
        print(f"✗ Error al crear esquema: {e}")
        conn.rollback()
        return False
    finally:
        cursor.close()

def insert_default_users():
    """Inserta usuarios por defecto para pruebas"""
    db = DatabaseConnection()
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        # Verificar si ya existen usuarios
        cursor.execute('SELECT COUNT(*) FROM usuarios')
        if cursor.fetchone()[0] > 0:
            print("✓ Ya existen usuarios en la BD")
            return
        
        # Insertar usuarios por defecto
        usuarios = [
            ('admin', 'admin123', 'Administrador', 'admin@panaderia.com', 'Administrador'),
            ('vendedor', 'vendedor123', 'Juan Vendedor', 'vendedor@panaderia.com', 'Vendedor'),
        ]
        
        for usuario in usuarios:
            cursor.execute('''
                INSERT INTO usuarios (nombre_usuario, contraseña, nombre_completo, email, rol)
                VALUES (?, ?, ?, ?, ?)
            ''', usuario)
        
        conn.commit()
        print("✓ Usuarios por defecto inseridos correctamente")
        
    except Exception as e:
        print(f"✗ Error al insertar usuarios: {e}")
        conn.rollback()

def initialize_database():
    """Función principal para inicializar la base de datos"""
    print("\n" + "="*50)
    print("INICIALIZANDO BASE DE DATOS")
    print("="*50)
    
    create_schema()
    
    # Ejecutar migraciones
    from .migration import remove_stock_minimo
    remove_stock_minimo()
    
    insert_default_users()
    
    print("="*50)
    print("Inicialización completada\n")

if __name__ == '__main__':
    initialize_database()
