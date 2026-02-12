"""
Modelo de Venta para gestionar transacciones de TPV
"""
from .base_model import BaseModel

class VentaModel(BaseModel):
    """Modelo para gestionar ventas y tickets"""
    
    def crear_venta(self, numero_ticket, usuario_id, total, descuento=0, observaciones=''):
        """Crea una nueva venta"""
        sql = '''
            INSERT INTO ventas (numero_ticket, usuario_id, total, descuento, observaciones, pagado)
            VALUES (?, ?, ?, ?, ?, 1)
        '''
        try:
            venta_id = self.execute(sql, (numero_ticket, usuario_id, total, descuento, observaciones))
            return venta_id
        except Exception as e:
            print(f"Error al crear venta: {e}")
            return None
    
    def agregar_detalle_venta(self, venta_id, producto_id, cantidad, precio_unitario):
        """Agrega un producto a una venta"""
        subtotal = cantidad * precio_unitario
        sql = '''
            INSERT INTO detalle_ventas (venta_id, producto_id, cantidad, precio_unitario, subtotal)
            VALUES (?, ?, ?, ?, ?)
        '''
        try:
            self.execute(sql, (venta_id, producto_id, cantidad, precio_unitario, subtotal))
            return True
        except Exception as e:
            print(f"Error al agregar detalle: {e}")
            return False
    
    def obtener_venta_por_id(self, venta_id):
        """Obtiene una venta específica"""
        sql = 'SELECT * FROM ventas WHERE id = ?'
        resultado = self.query(sql, (venta_id,))
        return resultado[0] if resultado else None
    
    def obtener_detalles_venta(self, venta_id):
        """Obtiene los detalles (líneas) de una venta"""
        sql = '''
            SELECT dv.*, p.nombre as nombre_producto 
            FROM detalle_ventas dv
            JOIN productos p ON dv.producto_id = p.id
            WHERE dv.venta_id = ?
        '''
        return self.query(sql, (venta_id,))
    
    def obtener_ventas_por_fecha(self, fecha_inicio, fecha_fin):
        """Obtiene ventas en un rango de fechas"""
        sql = '''
            SELECT * FROM ventas 
            WHERE DATE(fecha_venta) BETWEEN ? AND ?
            ORDER BY fecha_venta DESC
        '''
        return self.query(sql, (fecha_inicio, fecha_fin))
    
    def obtener_ventas_por_usuario(self, usuario_id):
        """Obtiene todas las ventas de un usuario"""
        sql = 'SELECT * FROM ventas WHERE usuario_id = ? ORDER BY fecha_venta DESC'
        return self.query(sql, (usuario_id,))
    
    def obtener_todas_ventas(self):
        """Obtiene todas las ventas"""
        sql = 'SELECT * FROM ventas ORDER BY fecha_venta DESC'
        return self.query(sql)
    
    def generador_numero_ticket(self):
        """Genera el siguiente número de ticket"""
        from datetime import datetime
        sql = 'SELECT COUNT(*) as total FROM ventas WHERE DATE(fecha_venta) = DATE(?)'
        resultado = self.query(sql, (datetime.now().date(),))
        numero_secuencial = resultado[0]['total'] + 1 if resultado else 1
        ticket_numero = f"TKT-{datetime.now().strftime('%Y%m%d')}-{numero_secuencial:04d}"
        return ticket_numero
