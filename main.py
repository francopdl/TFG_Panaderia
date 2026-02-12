"""
Punto de entrada principal de la aplicación
Sistema de Gestión de Panadería
"""
import sys
from pathlib import Path

# Agregar el directorio actual al path para los imports
root_dir = Path(__file__).parent
sys.path.insert(0, str(root_dir))

from database.db_init import initialize_database
from views import LoginWindow, MainWindow

def main():
    """Función principal que inicia la aplicación"""
    print("\n" + "="*60)
    print("SISTEMA DE GESTIÓN DE PANADERÍA")
    print("="*60 + "\n")
    
    try:
        # Inicializar la base de datos
        initialize_database()
        
        # Mostrar ventana de login
        print("Mostrando ventana de login...\n")
        login_window = LoginWindow()
        usuario = login_window.obtener_resultado()
        login_controller = login_window.obtener_controlador()
        
        # Si la autenticación fue exitosa, mostrar la ventana principal
        if usuario:
            print(f"\n✓ Iniciando aplicación principal para {usuario['nombre_completo']}...\n")
            MainWindow(usuario, login_controller)
        else:
            print("\n✗ Acceso denegado. La aplicación se cerrará.\n")
            sys.exit(0)
    except Exception as e:
        print(f"\n✗ Error en la función principal: {e}\n")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n✗ Error fatal en la aplicación: {e}\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)
