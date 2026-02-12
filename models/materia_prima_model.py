"""
Modelo para Materia Prima
"""
from .base_model import BaseModel

class MateriaPrimaModel(BaseModel):
    """Modelo para gestionar materia prima"""
    
    def obtener_todos(self):
        """Obtiene todos los registros de materia prima"""
        try:
            query = """
                SELECT id, nombre, descripcion, tipo, unidad_medida, stock, 
                       precio_unitario, proveedor, activo
                FROM materia_prima
                WHERE activo = 1
                ORDER BY nombre
            """
            return self.query(query)
        except Exception as e:
            print(f"Error al obtener materia prima: {e}")
            return []
    
    def crear(self, nombre, descripcion, tipo, unidad_medida, stock=0, precio_unitario=0, proveedor=''):
        """Crea un nuevo registro de materia prima"""
        try:
            query = """
                INSERT INTO materia_prima (nombre, descripcion, tipo, unidad_medida, 
                                          stock, precio_unitario, proveedor, activo)
                VALUES (?, ?, ?, ?, ?, ?, ?, 1)
            """
            self.execute(query, 
                        (nombre, descripcion, tipo, unidad_medida, stock, precio_unitario, proveedor))
            return True
        except Exception as e:
            print(f"Error al crear materia prima: {e}")
            return False
    
    def actualizar(self, id, nombre=None, descripcion=None, tipo=None, unidad_medida=None, precio_unitario=None, proveedor=None):
        """Actualiza un registro de materia prima"""
        try:
            campos = []
            valores = []
            
            if nombre is not None:
                campos.append("nombre = ?")
                valores.append(nombre)
            if descripcion is not None:
                campos.append("descripcion = ?")
                valores.append(descripcion)
            if tipo is not None:
                campos.append("tipo = ?")
                valores.append(tipo)
            if unidad_medida is not None:
                campos.append("unidad_medida = ?")
                valores.append(unidad_medida)
            if precio_unitario is not None:
                campos.append("precio_unitario = ?")
                valores.append(precio_unitario)
            if proveedor is not None:
                campos.append("proveedor = ?")
                valores.append(proveedor)
            
            if not campos:
                return False
            
            valores.append(id)
            query = f"UPDATE materia_prima SET {', '.join(campos)} WHERE id = ?"
            self.execute(query, valores)
            return True
        except Exception as e:
            print(f"Error al actualizar materia prima: {e}")
            return False
    
    def actualizar_cantidad(self, id, nueva_cantidad):
        """Actualiza el stock de materia prima"""
        try:
            query = "UPDATE materia_prima SET stock = ? WHERE id = ?"
            self.execute(query, (nueva_cantidad, id))
            return True
        except Exception as e:
            print(f"Error al actualizar stock: {e}")
            return False
    
    def desactivar(self, id):
        """Desactiva un registro de materia prima (soft delete)"""
        try:
            query = "UPDATE materia_prima SET activo = 0 WHERE id = ?"
            self.execute(query, (id,))
            return True
        except Exception as e:
            print(f"Error al desactivar materia prima: {e}")
            return False
    
    def obtener_bajo_stock(self):
        """Obtiene materia prima con stock bajo (solo para referencia)"""
        try:
            query = """
                SELECT id, nombre, stock
                FROM materia_prima
                WHERE activo = 1 AND stock <= 10
                ORDER BY nombre
            """
            return self.query(query)
        except Exception as e:
            print(f"Error al obtener materia prima bajo stock: {e}")
            return []

