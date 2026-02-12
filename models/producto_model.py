"""
Modelo de Producto para gestionar productos vendidos
"""
from .base_model import BaseModel

class ProductoModel(BaseModel):
    """Modelo para gestionar productos vendidos (pan, bollería, bebidas, etc)"""
    
    def obtener_todos_productos(self):
        """Obtiene todos los productos activos"""
        sql = 'SELECT * FROM productos WHERE activo = 1 ORDER BY nombre'
        return self.query(sql)
    
    def obtener_producto_por_id(self, producto_id):
        """Obtiene un producto específico por ID"""
        sql = 'SELECT * FROM productos WHERE id = ? AND activo = 1'
        resultado = self.query(sql, (producto_id,))
        return resultado[0] if resultado else None
    
    def obtener_productos_por_categoria(self, categoria):
        """Obtiene productos de una categoría específica"""
        sql = 'SELECT * FROM productos WHERE categoria = ? AND activo = 1 ORDER BY nombre'
        return self.query(sql, (categoria,))
    
    def crear_producto(self, nombre, descripcion, categoria, precio, stock=0):
        """Crea un nuevo producto"""
        sql = '''
            INSERT INTO productos (nombre, descripcion, categoria, precio, stock, activo)
            VALUES (?, ?, ?, ?, ?, 1)
        '''
        try:
            producto_id = self.execute(sql, (nombre, descripcion, categoria, precio, stock))
            return producto_id
        except Exception as e:
            print(f"Error al crear producto: {e}")
            return None
    
    def actualizar_producto(self, producto_id, nombre=None, descripcion=None, categoria=None, 
                           precio=None):
        """Actualiza los datos de un producto"""
        updates = []
        params = []
        
        if nombre:
            updates.append('nombre = ?')
            params.append(nombre)
        if descripcion:
            updates.append('descripcion = ?')
            params.append(descripcion)
        if categoria:
            updates.append('categoria = ?')
            params.append(categoria)
        if precio is not None:
            updates.append('precio = ?')
            params.append(precio)
        
        if not updates:
            return False
        
        params.append(producto_id)
        sql = f"UPDATE productos SET {', '.join(updates)}, fecha_modificacion = CURRENT_TIMESTAMP WHERE id = ?"
        
        try:
            self.execute(sql, params)
            return True
        except Exception as e:
            print(f"Error al actualizar producto: {e}")
            return False
    
    def actualizar_stock(self, producto_id, nueva_cantidad):
        """Actualiza el stock de un producto"""
        sql = 'UPDATE productos SET stock = ? WHERE id = ?'
        try:
            self.execute(sql, (nueva_cantidad, producto_id))
            return True
        except Exception as e:
            print(f"Error al actualizar stock: {e}")
            return False
    
    def desactivar_producto(self, producto_id):
        """Desactiva un producto"""
        sql = 'UPDATE productos SET activo = 0 WHERE id = ?'
        try:
            self.execute(sql, (producto_id,))
            return True
        except Exception as e:
            print(f"Error al desactivar producto: {e}")
            return False
    
    def obtener_productos_sin_stock(self):
        """Obtiene productos sin stock disponible"""
        sql = 'SELECT * FROM productos WHERE stock = 0 AND activo = 1'
        return self.query(sql)
