"""
Modelo base para acceder a la base de datos
"""
from database.db_connection import DatabaseConnection

class BaseModel:
    """Clase base para todos los modelos"""
    
    def __init__(self):
        self.db = DatabaseConnection()
    
    def query(self, sql, params=None):
        """Ejecuta una consulta SELECT"""
        return self.db.execute_query(sql, params)
    
    def execute(self, sql, params=None):
        """Ejecuta una consulta INSERT, UPDATE o DELETE"""
        return self.db.execute_update(sql, params)
