"""
Ejemplos de uso de los modelos y controladores
Este archivo proporciona ejemplos de cómo usar cada componente del sistema
"""

# =============================================================================
# EJEMPLO 1: Uso de UsuarioModel
# =============================================================================

def ejemplo_usuario_model():
    """Demuestra cómo usar el modelo de usuarios"""
    from models import UsuarioModel
    
    usuario_model = UsuarioModel()
    
    # Crear un nuevo usuario
    nuevo_usuario_id = usuario_model.crear_usuario(
        nombre_usuario='nuevo_vendedor',
        contraseña='pass123',
        nombre_completo='Juan García',
        email='juan@panaderia.com',
        rol='Vendedor'
    )
    print(f"Usuario creado con ID: {nuevo_usuario_id}")
    
    # Obtener usuario por nombre
    usuario = usuario_model.obtener_usuario_por_nombre('admin')
    print(f"Usuario encontrado: {usuario['nombre_completo']}")
    
    # Obtener todos los usuarios
    usuarios = usuario_model.obtener_todos_usuarios()
    print(f"Total de usuarios: {len(usuarios)}")
    
    # Actualizar usuario
    usuario_model.actualizar_usuario(
        usuario_id=nuevo_usuario_id,
        nombre_completo='Juan García López'
    )
    
    # Cambiar contraseña
    usuario_model.cambiar_contraseña(nuevo_usuario_id, 'nueva_pass456')
    
    # Desactivar usuario
    usuario_model.desactivar_usuario(nuevo_usuario_id)


# =============================================================================
# EJEMPLO 2: Uso de ProductoModel
# =============================================================================

def ejemplo_producto_model():
    """Demuestra cómo usar el modelo de productos"""
    from models import ProductoModel
    
    producto_model = ProductoModel()
    
    # Crear un nuevo producto
    nuevo_producto_id = producto_model.crear_producto(
        nombre='Pan Integral',
        descripcion='Pan integral de 400g',
        categoria='Pan',
        precio=3.50,
        stock=20,
        stock_minimo=5
    )
    print(f"Producto creado con ID: {nuevo_producto_id}")
    
    # Obtener todos los productos
    productos = producto_model.obtener_todos_productos()
    print(f"Total de productos: {len(productos)}")
    
    # Obtener productos por categoría
    panes = producto_model.obtener_productos_por_categoria('Pan')
    print(f"Panes disponibles: {len(panes)}")
    
    # Actualizar stock
    producto_model.actualizar_stock(nuevo_producto_id, 15)
    
    # Verificar productos con bajo stock
    bajo_stock = producto_model.obtener_productos_bajo_stock()
    print(f"Productos con bajo stock: {len(bajo_stock)}")


# =============================================================================
# EJEMPLO 3: Uso de LoginController
# =============================================================================

def ejemplo_login_controller():
    """Demuestra cómo usar el controlador de login"""
    from controllers import LoginController
    
    login_controller = LoginController()
    
    # Autenticar usuario
    usuario = login_controller.autenticar('admin', 'admin123')
    if usuario:
        print(f"Usuario autenticado: {usuario['nombre_completo']}")
    
    # Verificar si es administrador
    es_admin = login_controller.es_administrador()
    print(f"¿Es administrador? {es_admin}")
    
    # Verificar acceso a módulos
    tiene_acceso_ventas = login_controller.tiene_acceso_a('ventas')
    tiene_acceso_admin = login_controller.tiene_acceso_a('administracion')
    print(f"Acceso a ventas: {tiene_acceso_ventas}")
    print(f"Acceso a administración: {tiene_acceso_admin}")
    
    # Obtener usuario actual
    usuario_actual = login_controller.obtener_usuario_actual()
    print(f"Usuario actual: {usuario_actual['nombre_completo']}")
    
    # Cerrar sesión
    login_controller.cerrar_sesion()


# =============================================================================
# EJEMPLO 4: Uso de VentaController
# =============================================================================

def ejemplo_venta_controller():
    """Demuestra cómo usar el controlador de ventas"""
    from controllers import VentaController
    
    # Crear controlador de venta para el usuario con ID 1
    venta_controller = VentaController(usuario_id=1)
    
    # Crear una nueva venta
    venta = venta_controller.crear_nueva_venta()
    print(f"Nueva venta creada: {venta['numero_ticket']}")
    
    # Agregar productos a la venta
    venta_controller.agregar_producto_a_venta(producto_id=1, cantidad=2)
    venta_controller.agregar_producto_a_venta(producto_id=2, cantidad=1)
    
    # Ver la venta temporal
    venta_actual = venta_controller.obtener_venta_temporal()
    print(f"Total de venta: ${venta_actual['total']}")
    
    # Modificar cantidad de producto
    venta_controller.modificar_cantidad_producto(indice=0, nueva_cantidad=3)
    
    # Aplicar descuento
    venta_controller.aplicar_descuento(monto_descuento=5.00)
    
    # Confirmar venta
    venta_id = venta_controller.confirmar_venta(observaciones="Cliente habitual")
    print(f"Venta confirmada con ID: {venta_id}")


# =============================================================================
# EJEMPLO 5: Inicialización de base de datos
# =============================================================================

def ejemplo_inicializacion_bd():
    """Demuestra cómo inicializar la base de datos"""
    from database.db_init import initialize_database
    
    # Inicializar la base de datos (crea tablas y usuario por defecto)
    initialize_database()
    
    print("Base de datos inicializada correctamente")


# =============================================================================
# EJECUCIÓN DE EJEMPLOS
# =============================================================================

if __name__ == '__main__':
    print("="*60)
    print("EJEMPLOS DE USO DEL SISTEMA")
    print("="*60)
    
    print("\n1. Ejemplo 1: UsuarioModel")
    print("-"*60)
    # ejemplo_usuario_model()
    
    print("\n2. Ejemplo 2: ProductoModel")
    print("-"*60)
    # ejemplo_producto_model()
    
    print("\n3. Ejemplo 3: LoginController")
    print("-"*60)
    # ejemplo_login_controller()
    
    print("\n4. Ejemplo 4: VentaController")
    print("-"*60)
    # ejemplo_venta_controller()
    
    print("\n5. Ejemplo 5: Inicialización de BD")
    print("-"*60)
    # ejemplo_inicializacion_bd()
    
    print("\nDescomenta los ejemplos que desees ejecutar en el bloque principal")
