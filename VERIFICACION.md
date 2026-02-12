# VERIFICACIÓN DE INSTALACIÓN

Este documento te ayudará a verificar que el proyecto esté correctamente configurado.

## Estructura de Carpetas

```
TFG/
├── main.py                          ✓ Archivo principal de ejecución
├── INICIO_RAPIDO.md                 ✓ Guía de inicio rápido
├── README.md                        ✓ Documentación general
├── DESARROLLO.md                    ✓ Guía de desarrollo
├── ESTRUCTURA.md                    ✓ Descripción de archivos
├── ROADMAP.md                       ✓ Versiones futuras
├── EJEMPLOS.py                      ✓ Ejemplos de uso
├── requirements.txt                 ✓ Dependencias
├── .gitignore                       ✓ Archivo ignorar Git
│
├── database/
│   ├── __init__.py                  ✓ Inicializador del módulo
│   ├── db_connection.py             ✓ Conexión a SQLite
│   └── db_init.py                   ✓ Inicialización de schema
│
├── models/
│   ├── __init__.py                  ✓ Inicializador del módulo
│   ├── base_model.py                ✓ Clase base de modelos
│   ├── usuario_model.py             ✓ Modelo de usuarios
│   ├── producto_model.py            ✓ Modelo de productos
│   └── venta_model.py               ✓ Modelo de ventas
│
├── controllers/
│   ├── __init__.py                  ✓ Inicializador del módulo
│   ├── login_controller.py          ✓ Controlador de login
│   └── venta_controller.py          ✓ Controlador de ventas
│
├── views/
│   ├── __init__.py                  ✓ Inicializador del módulo
│   ├── login_window.py              ✓ Ventana de login
│   └── main_window.py               ✓ Ventana principal
│
└── config/
    ├── __init__.py                  ✓ Inicializador del módulo
    └── config.py                    ✓ Configuración del proyecto
```

## Checklist de Ejecución

Por favor, verifica los siguientes pasos:

### 1. Requisitos del Sistema
- [ ] Python 3.7 o superior instalado
  - Comprobación: `python --version`
- [ ] Pip instalado (gestor de paquetes)
  - Comprobación: `pip --version`

### 2. Estructura del Proyecto
- [ ] Carpeta TFG existe en el lugar correcto
- [ ] Todas las subcarpetas existen (database, models, controllers, views, config)
- [ ] Todos los archivos Python existen
- [ ] Archivo main.py está en la raíz

### 3. Permisos y Acceso
- [ ] Tienes permisos para leer los archivos
- [ ] Tienes permisos para crear carpeta 'data/'
- [ ] Tienes permisos para crear archivos en 'data/'

### 4. Primér Inicio
En terminal/CMD, ejecuta desde la carpeta TFG:

```bash
python main.py
```

Verifica que:
- [ ] No haya errores de ImportError
- [ ] Aparezca la ventana de login
- [ ] Se muestre "INICIALIZANDO BASE DE DATOS" en la consola
- [ ] Se cree carpeta 'data/' con archivo 'panaderia.db'

### 5. Test de Login
- [ ] Puedas ingresar con admin / admin123
- [ ] Puedas ingresar con vendedor / vendedor123
- [ ] Falle el login con credenciales incorrectas
- [ ] Se abra MainWindow después de login exitoso

### 6. Test de Interfaz
- [ ] MainWindow muestre menú superior
- [ ] MainWindow muestre menú lateral
- [ ] MainWindow muestre área de contenido central
- [ ] Puedas hacer click en botones del menú lateral
- [ ] Puedas hacer click en opciones del menú superior

### 7. Test de Cierre
- [ ] Puedas cerrar sesión desde Ayuda → Cerrar Sesión
- [ ] Se vuelva a mostrar login
- [ ] Puedas cerrar sin errores
- [ ] No haya mensajes de error en consola

## Solución de Problemas

### El programa no inicia

**Error: "ModuleNotFoundError: No module named 'tkinter'"**
```bash
# Windows
python -m pip install tk

# Linux (Ubuntu/Debian)
sudo apt-get install python3-tk

# macOS
# Debería estar incluido, sino:
# Instala Python desde python.org
```

**Error: "No such table: usuarios"**
- Elimina la carpeta `data/` si existe
- Vuelve a ejecutar `python main.py`
- Debería crear la BD automáticamente

### La interfaz se ve rara

**Problema: Ventana muy grande/pequeña**
- Edita `views/main_window.py`
- Cambia `self.ventana.geometry("1000x600")`
- Ajusta los números según tu pantalla

**Problema: Fuentes ilegibles**
- Edita todos los archivos `.py` de `views/`
- Reemplaza `font=("Arial", 10)` por `font=("Helvetica", 10)`

### No puedo autenticarme

**Los usuarios predefinidos son:**
- Usuario: `admin` | Contraseña: `admin123`
- Usuario: `vendedor` | Contraseña: `vendedor123`

Asegúrate de escribir exactamente como aparece arriba (sensible a mayúsculas).

## Información de la Base de Datos

La base de datos se crea automáticamente en:
```
TFG/data/panaderia.db
```

### Inspeccionando la BD (opcional)

Si tienes SQLite instalado, puedes ver la BD:

```bash
# Instalar SQLite3 (si no está)
pip install sqlite3

# Acceder a la BD
sqlite3 data/panaderia.db

# Comandos útiles en SQLite
.tables                           # Ver todas las tablas
SELECT * FROM usuarios;           # Ver usuarios
SELECT * FROM productos;          # Ver productos
SELECT COUNT(*) FROM usuarios;    # Contar usuarios
.quit                            # Salir
```

## Comandos Útiles

```bash
# Ver versión de Python
python --version

# Verificar estructura (desde carpeta TFG)
dir  # Windows
ls   # Linux/macOS

# Ejecutar con output detallado
python -v main.py

# Limpiar caché de Python
python -c "import pathlib; [p.unlink() for p in pathlib.Path('.').rglob('*.pyc')]"
python -c "import pathlib; [p.rmdir() for p in pathlib.Path('.').rglob('__pycache__')]"
```

## Documentación

Para entender mejor el proyecto, lee estos archivos en orden:

1. **INICIO_RAPIDO.md** - Comienza aquí
2. **README.md** - Visión general del proyecto
3. **ESTRUCTURA.md** - Descripción detallada de archivos
4. **DESARROLLO.md** - Guía para desarrolladores
5. **EJEMPLOS.py** - Ejemplos de código
6. **ROADMAP.md** - Versiones futuras

## Contato y Soporte

Si tienes problemas:

1. **Revisa los logs en consola** - Los errores están detallados
2. **Lee la sección de Solución de Problemas** - Arriba de este documento
3. **Verifica la estructura del proyecto** - Asegúrate que todo esté en su lugar
4. **Consulta la documentación** - README.md y DESARROLLO.md

## Éxito

Si completaste todos los checkpoints, ¡túu proyecto está correctamente instalado!

Para comenzar a usar la aplicación:
```bash
python main.py
```

¡Bienvenido al Sistema de Gestión de Panadería! 🥖
