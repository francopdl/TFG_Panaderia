"""
Controlador de Autenticación y Login
"""
from models import UsuarioModel

class LoginController:
    """Controlador para gestionar el login de usuarios"""
    
    def __init__(self):
        self.usuario_model = UsuarioModel()
        self.usuario_actual = None
    
    def autenticar(self, nombre_usuario, contraseña):
        """
        Autentica un usuario con sus credenciales
        Retorna el usuario si es válido, None si no
        """
        usuario = self.usuario_model.verificar_credenciales(nombre_usuario, contraseña)
        if usuario:
            self.usuario_actual = usuario
            print(f"✓ Usuario autenticado: {usuario['nombre_completo']} ({usuario['rol']})")
            return usuario
        else:
            print("✗ Credenciales inválidas")
            return None
    
    def cerrar_sesion(self):
        """Cierra la sesión del usuario actual"""
        if self.usuario_actual:
            print(f"✓ Sesión cerrada: {self.usuario_actual['nombre_completo']}")
            self.usuario_actual = None
    
    def obtener_usuario_actual(self):
        """Retorna el usuario autenticado actualmente"""
        return self.usuario_actual
    
    def es_administrador(self):
        """Verifica si el usuario actual es administrador"""
        return self.usuario_actual and self.usuario_actual['rol'] == 'Administrador'
    
    def es_vendedor(self):
        """Verifica si el usuario actual es vendedor"""
        return self.usuario_actual and self.usuario_actual['rol'] == 'Vendedor'
    
    def tiene_acceso_a(self, modulo):
        """
        Verifica si el usuario tiene acceso a un módulo específico
        Módulos: 'ventas', 'stock', 'produccion', 'distribucion', 'administracion'
        """
        if not self.usuario_actual:
            return False
        
        accesos = {
            'administrador': ['ventas', 'stock', 'produccion', 'distribucion', 'administracion'],
            'vendedor': ['ventas']
        }
        
        rol = self.usuario_actual['rol'].lower()
        return modulo in accesos.get(rol, [])
