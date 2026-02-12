"""
Script de migración para remover stock_minimo de la base de datos
"""
from .db_connection import DatabaseConnection

def remove_stock_minimo():
    """
    Migración: Remueve el campo stock_minimo de las tablas productos y materia_prima
    Esta migración es necesaria para simplificar el modelo de datos
    """
    db = DatabaseConnection()
    conn = db.get_connection()
    cursor = conn.cursor()
    
    try:
        # Verificar si la columna existe antes de intentar eliminarla
        cursor.execute("PRAGMA table_info(productos)")
        columns = [col[1] for col in cursor.fetchall()]
        
        if 'stock_minimo' in columns:
            print("🔄 Migrando tabla productos...")
            
            # SQLite no permite DROP COLUMN directamente en versiones antiguas
            # Usamos una migración ALTER TABLE
            
            # Crear tabla temporal
            cursor.execute('''
                CREATE TABLE productos_temp AS 
                SELECT id, nombre, descripcion, categoria, precio, stock, activo, 
                       fecha_creacion, fecha_modificacion
                FROM productos
            ''')
            
            # Eliminar tabla original
            cursor.execute('DROP TABLE productos')
            
            # Renombrar tabla temporal
            cursor.execute('ALTER TABLE productos_temp RENAME TO productos')
            
            print("✅ Tabla productos migrada correctamente")
        
        # Verificar materia_prima
        cursor.execute("PRAGMA table_info(materia_prima)")
        columns = [col[1] for col in cursor.fetchall()]
        
        if 'stock_minimo' in columns:
            print("🔄 Migrando tabla materia_prima...")
            
            # Crear tabla temporal
            cursor.execute('''
                CREATE TABLE materia_prima_temp AS 
                SELECT id, nombre, descripcion, tipo, unidad_medida, stock, 
                       precio_unitario, proveedor, activo, fecha_creacion, fecha_modificacion
                FROM materia_prima
            ''')
            
            # Eliminar tabla original
            cursor.execute('DROP TABLE materia_prima')
            
            # Renombrar tabla temporal
            cursor.execute('ALTER TABLE materia_prima_temp RENAME TO materia_prima')
            
            print("✅ Tabla materia_prima migrada correctamente")
        
        # Recrear dependencias como indices
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_productos_activo ON productos(activo)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_materia_prima_activo ON materia_prima(activo)')
        
        conn.commit()
        print("✅ Migración completada exitosamente")
        return True
        
    except Exception as e:
        print(f"❌ Error en migración: {e}")
        conn.rollback()
        return False
