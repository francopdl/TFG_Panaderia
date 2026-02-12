"""
Módulo de conexión a la base de datos SQLite
"""
import sqlite3
import os
from pathlib import Path

class DatabaseConnection:
    """Maneja la conexión a la base de datos SQLite"""
    
    _instance = None
    _connection = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        self.db_path = self._get_db_path()
        if self._connection is None:
            self.connect()
    
    @staticmethod
    def _get_db_path():
        """Obtiene la ruta de la base de datos"""
        # Crear carpeta 'data' si no existe
        data_dir = Path(__file__).parent.parent / 'data'
        data_dir.mkdir(exist_ok=True)
        return data_dir / 'panaderia.db'
    
    def connect(self):
        """Establece la conexión a la base de datos"""
        try:
            self._connection = sqlite3.connect(
                str(self.db_path),
                check_same_thread=False
            )
            self._connection.row_factory = sqlite3.Row
            print(f"Conexión a BD establecida: {self.db_path}")
        except sqlite3.Error as e:
            print(f"Error al conectar a la BD: {e}")
            raise
    
    def get_connection(self):
        """Retorna la conexión actual"""
        if self._connection is None:
            self.connect()
        return self._connection
    
    def execute_query(self, query, params=None):
        """Ejecuta una consulta SELECT"""
        try:
            cursor = self._connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            return cursor.fetchall()
        except sqlite3.Error as e:
            print(f"Error en SELECT: {e}")
            raise
    
    def execute_update(self, query, params=None):
        """Ejecuta una consulta INSERT, UPDATE o DELETE"""
        try:
            cursor = self._connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self._connection.commit()
            return cursor.lastrowid
        except sqlite3.Error as e:
            self._connection.rollback()
            print(f"Error en UPDATE: {e}")
            raise
    
    def close(self):
        """Cierra la conexión a la base de datos"""
        if self._connection:
            self._connection.close()
            self._connection = None
            print("Conexión a BD cerrada")
