"""
Script para ejecutar migraciones de base de datos
"""
import sys
import os

# Agregar la ruta al path
sys.path.insert(0, os.path.dirname(__file__))

from database.migration import remove_stock_minimo

if __name__ == '__main__':
    print("Ejecutando migraciones...")
    result = remove_stock_minimo()
    if result:
        print("✅ Migraciones completadas exitosamente")
    else:
        print("❌ Error en las migraciones")
        print("\nPuedes intentar eliminar la base de datos y reiniciar:")
        print("DEL data\\panaderia.db")
