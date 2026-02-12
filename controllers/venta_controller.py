"""
Controlador de Ventas (TPV)
"""
from models import VentaModel, ProductoModel

class VentaController:
    """Controlador para gestionar las ventas del TPV"""
    
    def __init__(self, usuario_id):
        self.venta_model = VentaModel()
        self.producto_model = ProductoModel()
        self.usuario_id = usuario_id
        self.venta_temporal = None
        self.items_temporales = []
    
    def crear_nueva_venta(self):
        """Crea una nueva venta temporal"""
        self.items_temporales = []
        self.venta_temporal = {
            'numero_ticket': self.venta_model.generador_numero_ticket(),
            'usuario_id': self.usuario_id,
            'items': [],
            'total': 0.0,
            'descuento': 0.0
        }
        return self.venta_temporal
    
    def agregar_producto_a_venta(self, producto_id, cantidad):
        """Agrega un producto a la venta temporal"""
        if not self.venta_temporal:
            return False
        
        producto = self.producto_model.obtener_producto_por_id(producto_id)
        if not producto:
            print(f"✗ Producto {producto_id} no encontrado")
            return False
        
        if producto['stock'] < cantidad:
            print(f"✗ Stock insuficiente. Disponible: {producto['stock']}")
            return False
        
        item = {
            'producto_id': producto_id,
            'nombre': producto['nombre'],
            'cantidad': cantidad,
            'precio_unitario': producto['precio'],
            'subtotal': cantidad * producto['precio']
        }
        
        self.venta_temporal['items'].append(item)
        self._recalcular_total()
        return True
    
    def quitar_producto_de_venta(self, indice):
        """Quita un producto de la venta temporal por índice"""
        if 0 <= indice < len(self.venta_temporal['items']):
            del self.venta_temporal['items'][indice]
            self._recalcular_total()
            return True
        return False
    
    def modificar_cantidad_producto(self, indice, nueva_cantidad):
        """Modifica la cantidad de un producto"""
        if 0 <= indice < len(self.venta_temporal['items']):
            item = self.venta_temporal['items'][indice]
            producto = self.producto_model.obtener_producto_por_id(item['producto_id'])
            
            if producto['stock'] < nueva_cantidad:
                print(f"✗ Stock insuficiente. Disponible: {producto['stock']}")
                return False
            
            item['cantidad'] = nueva_cantidad
            item['subtotal'] = nueva_cantidad * item['precio_unitario']
            self._recalcular_total()
            return True
        return False
    
    def aplicar_descuento(self, monto_descuento):
        """Aplica un descuento a la venta"""
        if monto_descuento > 0 and monto_descuento < self.venta_temporal['total']:
            self.venta_temporal['descuento'] = monto_descuento
            self._recalcular_total()
            return True
        return False
    
    def _recalcular_total(self):
        """Recalcula el total de la venta"""
        subtotal = sum(item['subtotal'] for item in self.venta_temporal['items'])
        self.venta_temporal['total'] = subtotal - self.venta_temporal['descuento']
    
    def confirmar_venta(self, observaciones=''):
        """Confirma la venta y la guarda en la BD"""
        if not self.venta_temporal or not self.venta_temporal['items']:
            print("✗ No hay productos en la venta")
            return False
        
        try:
            # Crear la venta
            venta_id = self.venta_model.crear_venta(
                self.venta_temporal['numero_ticket'],
                self.usuario_id,
                self.venta_temporal['total'],
                self.venta_temporal['descuento'],
                observaciones
            )
            
            if not venta_id:
                return False
            
            # Agregar detalles de venta y descontar stock
            for item in self.venta_temporal['items']:
                self.venta_model.agregar_detalle_venta(
                    venta_id,
                    item['producto_id'],
                    item['cantidad'],
                    item['precio_unitario']
                )
                
                # Descontar stock del producto
                producto = self.producto_model.obtener_producto_por_id(item['producto_id'])
                nuevo_stock = producto['stock'] - item['cantidad']
                self.producto_model.actualizar_stock(item['producto_id'], nuevo_stock)
            
            print(f"✓ Venta {venta_id} confirmada exitosamente")
            self.venta_temporal = None
            self.items_temporales = []
            return venta_id
            
        except Exception as e:
            print(f"✗ Error al confirmar venta: {e}")
            return False
    
    def cancelar_venta(self):
        """Cancela la venta temporal actual"""
        self.venta_temporal = None
        self.items_temporales = []
        print("✓ Venta cancelada")
    
    def obtener_venta_temporal(self):
        """Retorna la venta temporal actual"""
        return self.venta_temporal
