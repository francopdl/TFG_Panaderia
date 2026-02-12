"""
Script para crear productos de ejemplo en la base de datos
Ejecutar una sola vez para cargar productos de prueba
"""

from models import ProductoModel

def crear_productos_ejemplo():
    """Crea una lista de productos de ejemplo para probar el TPV"""
    producto_model = ProductoModel()
    
    productos = [
        {'nombre': 'Pan Blanco', 'categoria': 'Pan', 'precio': 2.50, 'stock': 25},
        {'nombre': 'Pan Integral', 'categoria': 'Pan', 'precio': 3.00, 'stock': 20},
        {'nombre': 'Croissant', 'categoria': 'Bollería', 'precio': 2.00, 'stock': 30},
        {'nombre': 'Medialuna', 'categoria': 'Bollería', 'precio': 1.50, 'stock': 40},
        {'nombre': 'Empanada Carne', 'categoria': 'Bollería', 'precio': 3.50, 'stock': 15},
        {'nombre': 'Café', 'categoria': 'Bebidas', 'precio': 1.00, 'stock': 100},
        {'nombre': 'Café con leche', 'categoria': 'Bebidas', 'precio': 1.50, 'stock': 80},
        {'nombre': 'Jugo Natural', 'categoria': 'Bebidas', 'precio': 2.00, 'stock': 50},
        {'nombre': 'Alfajor', 'categoria': 'Dulces', 'precio': 2.50, 'stock': 35},
        {'nombre': 'Brownie', 'categoria': 'Dulces', 'precio': 3.00, 'stock': 25},
        {'nombre': 'Tarta de Chocolate', 'categoria': 'Dulces', 'precio': 4.00, 'stock': 10},
        {'nombre': 'Baguette', 'categoria': 'Pan', 'precio': 4.50, 'stock': 12},
    ]
    
    print("🔄 Creando productos de ejemplo...")
    
    for prod in productos:
        try:
            producto_model.crear_producto(
                nombre=prod['nombre'],
                descripcion=f"Producto de ejemplo - {prod['nombre']}",
                categoria=prod['categoria'],
                precio=prod['precio'],
                stock=prod['stock']
            )
            print(f"✅ {prod['nombre']} creado correctamente")
        except Exception as e:
            print(f"⚠️  {prod['nombre']}: {str(e)}")
    
    print("\n✅ Productos de ejemplo creados exitosamente")
    print("Ahora puedes usar el TPV para hacer ventas de prueba")

if __name__ == '__main__':
    crear_productos_ejemplo()
