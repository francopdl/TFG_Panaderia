"""
Modelo de Usuario para el sistema de login
"""
from .base_model import BaseModel

class UsuarioModel(BaseModel):
    """Modelo para gestionar usuarios y autenticación"""
    
    def obtener_usuario_por_nombre(self, nombre_usuario):
        """Obtiene un usuario por su nombre de usuario"""
        sql = 'SELECT * FROM usuarios WHERE nombre_usuario = ?'
        resultado = self.query(sql, (nombre_usuario,))
        return resultado[0] if resultado else None
    
    def verificar_credenciales(self, nombre_usuario, contraseña):
        """Verifica si las credenciales son correctas"""
        usuario = self.obtener_usuario_por_nombre(nombre_usuario)
        if usuario and usuario['contraseña'] == contraseña and usuario['activo']:
            return usuario
        return None
    
    def obtener_usuario_por_id(self, usuario_id):
        """Obtiene un usuario por su ID"""
        sql = 'SELECT * FROM usuarios WHERE id = ?'
        resultado = self.query(sql, (usuario_id,))
        return resultado[0] if resultado else None
    
    def obtener_todos(self):
        """Obtiene todos los usuarios activos"""
        sql = 'SELECT id, nombre_usuario, nombre_completo, email, rol, activo FROM usuarios WHERE activo = 1'
        return self.query(sql)
    
    def obtener_todos_usuarios(self):
        """Obtiene todos los usuarios activos"""
        return self.obtener_todos()
    
    def crear_usuario(self, nombre_usuario, nombre_completo, email, contraseña, rol):
        """Crea un nuevo usuario"""
        sql = '''
            INSERT INTO usuarios (nombre_usuario, contraseña, nombre_completo, email, rol, activo)
            VALUES (?, ?, ?, ?, ?, 1)
        '''
        try:
            usuario_id = self.execute(sql, (nombre_usuario, contraseña, nombre_completo, email, rol))
            return usuario_id
        except Exception as e:
            print(f"Error al crear usuario: {e}")
            return None
    
    def actualizar_usuario(self, usuario_id, nombre_completo=None, email=None, rol=None, contraseña=None):
        """Actualiza los datos de un usuario"""
        updates = []
        params = []
        
        if nombre_completo:
            updates.append('nombre_completo = ?')
            params.append(nombre_completo)
        if email:
            updates.append('email = ?')
            params.append(email)
        if rol:
            updates.append('rol = ?')
            params.append(rol)
        if contraseña:
            updates.append('contraseña = ?')
            params.append(contraseña)
        
        if not updates:
            return False
        
        params.append(usuario_id)
        sql = f"UPDATE usuarios SET {', '.join(updates)}, fecha_modificacion = CURRENT_TIMESTAMP WHERE id = ?"
        
        try:
            self.execute(sql, params)
            return True
        except Exception as e:
            print(f"Error al actualizar usuario: {e}")
            return False
    
    def desactivar_usuario(self, usuario_id):
        """Desactiva un usuario"""
        sql = 'UPDATE usuarios SET activo = 0 WHERE id = ?'
        try:
            self.execute(sql, (usuario_id,))
            return True
        except Exception as e:
            print(f"Error al desactivar usuario: {e}")
            return False
    
    def cambiar_contraseña(self, usuario_id, contraseña_nueva):
        """Cambia la contraseña de un usuario"""
        sql = 'UPDATE usuarios SET contraseña = ? WHERE id = ?'
        try:
            self.execute(sql, (contraseña_nueva, usuario_id))
            return True
        except Exception as e:
            print(f"Error al cambiar contraseña: {e}")
            return False
