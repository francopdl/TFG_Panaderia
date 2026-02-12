# 📋 ÍNDICE PRINCIPAL - Sistema de Gestión de Panadería

## 🚀 COMIENZA POR AQUÍ

Bienvenido al Sistema de Gestión de Panadería. Si es la primera vez, sigue este orden:

### 1️⃣ **Primer paso**: Lee [INICIO_RAPIDO.md](INICIO_RAPIDO.md)
   - Instrucciones para ejecutar la aplicación en 5 minutos
   - Usuarios de prueba precargados
   - Problemas comunes y soluciones rápidas

### 2️⃣ **Segundo paso**: Ejecuta la aplicación
   ```bash
   python main.py
   ```
   - La base de datos se crea automáticamente
   - Verifica que la ventana de login aparezca
   - Prueba con usuario: `admin` contraseña: `admin123`

### 3️⃣ **Tercer paso**: Lee [VERIFICACION.md](VERIFICACION.md)
   - Checklist para confirmar que todo funciona
   - Solución de problemas específicos
   - Comandos útiles para debugging

---

## 📚 DOCUMENTACIÓN COMPLETA

### Para Usuarios
- [INICIO_RAPIDO.md](INICIO_RAPIDO.md) - **Guía rápida de 5 minutos**
- [README.md](README.md) - Descripción general del proyecto
- [VERIFICACION.md](VERIFICACION.md) - Checklist de instalación

### Para Desarrolladores
- [DESARROLLO.md](DESARROLLO.md) - **Guía completa de desarrollo**
  - Arquitectura MVC explicada
  - Patrones y convenciones
  - Cómo agregar nuevas características
  - Testing y debugging
  
- [ESTRUCTURA.md](ESTRUCTURA.md) - **Descripción detallada de cada archivo**
  - Qué contiene cada carpeta
  - Responsabilidad de cada módulo
  - Líneas de código por componente
  
- [ROADMAP.md](ROADMAP.md) - **Versiones futuras y planificación**
  - Características planeadas
  - Timeline estimado
  - Dependencias futuras

### Para Ejemplos
- [EJEMPLOS.py](EJEMPLOS.py) - **Código de ejemplo**
  - Cómo usar cada modelo
  - Cómo usar cada controlador
  - Casos de uso comunes

---

## 🎯 ESTRUCTURA DEL PROYECTO

```
TFG/
├─ main.py                    🟢 EJECUTA ESTO
│
├─ 📂 database/               💾 Persistencia de datos
│  ├─ db_connection.py        Conexión SQLite
│  └─ db_init.py             Crear/inicializar BD
│
├─ 📂 models/                 📊 Acceso a datos
│  ├─ base_model.py          Clase padre
│  ├─ usuario_model.py       CRUD usuarios
│  ├─ producto_model.py      CRUD productos
│  └─ venta_model.py         CRUD ventas
│
├─ 📂 controllers/            ⚙️ Lógica de negocio
│  ├─ login_controller.py     Autenticación
│  └─ venta_controller.py     Lógica TPV
│
├─ 📂 views/                  🎨 Interfaz gráfica
│  ├─ login_window.py         Ventana de login
│  └─ main_window.py          Ventana principal
│
├─ 📂 config/                 ⚙️ Configuración
│  └─ config.py              Constantes del proyecto
│
└─ 📂 data/                   💾 Base de datos
   └─ panaderia.db           (se crea automáticamente)
```

---

## 🎓 GUÍA RÁPIDA DE ARQUITECTURA

El proyecto sigue **Arquitectura MVC** (Model-View-Controller):

```
┌─────────────────────────────┐
│    USUARIO / INTERFAZ       │
└──────────────┬──────────────┘
               │
        ┌──────▼──────┐
        │    VIEWS    │  Tkinter, ventanas
        │ (Interfaz)  │  (views/*.py)
        └──────┬──────┘
               │
        ┌──────▼──────────────┐
        │  CONTROLLERS        │  Lógica de negocio
        │ (Lógica de app)     │  (controllers/*.py)
        └──────┬──────────────┘
               │
        ┌──────▼──────────────┐
        │  MODELS             │  Acceso a datos
        │ (Datos de app)      │  (models/*.py)
        └──────┬──────────────┘
               │
        ┌──────▼──────────────┐
        │  DATABASE           │  Persistencia
        │ (Almacenamiento)    │  (database/*.py)
        └─────────────────────┘
```

---

## 👥 USUARIOS DE PRUEBA (YA CONFIGURADOS)

```
Administrador:
  Usuario: admin
  Contraseña: admin123
  Acceso: Todos los módulos

Vendedor:
  Usuario: vendedor
  Contraseña: vendedor123
  Acceso: Solo ventas (TPV)
```

---

## 📱 MÓDULOS DISPONIBLES

### ✅ Implementados (v1.0)
- **Login**: Sistema de autenticación con roles
- **Interfaz Principal**: Menú y navegación
- **Estructura de BD**: Schema completo diseñado

### 🔄 En Desarrollo (v1.1)
- **TPV**: Sistema completo de punto de venta

### 📋 Planificados (v1.5+)
- **Stock de Productos**: Gestión de inventario
- **Materia Prima**: Control de ingredientes
- **Producción**: Fabricación de productos
- **Distribución**: Entregas a clientes
- **Reportes**: Análisis de ventas

---

## 💡 CASOS DE USO PRINCIPALES

### 1. Administrador entra al sistema
```
1. Ejecuta main.py
2. Login con admin/admin123
3. Accede a todos los módulos
4. Puede crear usuarios, ver reportes, etc.
```

### 2. Vendedor realiza una venta
```
1. Ejecuta main.py
2. Login con vendedor/vendedor123
3. Entra al módulo de Ventas (TPV)
4. Selecciona productos
5. Genera ticket
6. Stock se descuenta automáticamente
```

### 3. Fabricar pan (futuro)
```
1. Admin selecciona "Producción"
2. Elige receta de pan
3. Sistema calcula materia prima necesaria
4. Se descuenta autom áticamente
5. Aumenta stock de productos terminados
```

---

## 🔧 PARA DESARROLLADORES

### Agregar nuevo modelo
```python
# 1. Crear archivo models/nuevo_model.py
from .base_model import BaseModel
class NuevoModel(BaseModel):
    def mi_metodo(self):
        pass

# 2. Exportar en models/__init__.py
from .nuevo_model import NuevoModel

# 3. Usar en código
from models import NuevoModel
```

### Agregar nuevo controlador
```python
# 1. Crear archivo controllers/nuevo_controller.py
from models import NuevoModel
class NuevoController:
    def __init__(self):
        self.modelo = NuevoModel()

# 2. Exportar en controllers/__init__.py
from .nuevo_controller import NuevoController

# 3. Usar en vistas
from controllers import NuevoController
```

### Agregar nueva vista
```python
# 1. Crear archivo views/nueva_window.py
import tkinter as tk
class NuevaWindow:
    def __init__(self, parent):
        # Tu código Tkinter aquí
        pass

# 2. Usar en MainWindow
self.nueva_ventana = NuevaWindow(self.ventana)
```

---

## 📞 AYUDA Y SOPORTE

### Si la aplicación no inicia
1. Lee [VERIFICACION.md](VERIFICACION.md)
2. Verifica que Python 3.7+ esté instalado
3. Corre: `python -m pip install tk`
4. Mira sección "Solución de Problemas"

### Si quieres entender el código
1. Lee [DESARROLLO.md](DESARROLLO.md)
2. Lee [ESTRUCTURA.md](ESTRUCTURA.md)
3. Ejecuta ejemplos en [EJEMPLOS.py](EJEMPLOS.py)

### Si quieres agregar características
1. Lee [DESARROLLO.md](DESARROLLO.md) - Sección "Cómo agregar"
2. Sigue los patrones del código existente
3. Revisa [ROADMAP.md](ROADMAP.md) para inspiración

### Si está en [ROADMAP.md](ROADMAP.md) tu idea
¡Perfecto! The features están planificadas.  
Puedes implementarlas y contribuir.

---

## ✨ CARACTERÍSTICAS PRINCIPALES

### 🔐 Seguridad
- Sistema de login con credenciales
- Roles y control de acceso
- Validación de datos

### 📊 Base de Datos
- SQLite local
- 10 tablas relacionadas
- Transacciones seguras
- Auditoría de movimientos

### 🏗️ Arquitectura
- Patrón MVC
- Separación de capas
- Código modular y escalable
- Fácil de mantener y extender

### 📚 Documentación
- 6 archivos de documentación
- Ejemplos de código
- Guías de desarrollo
- Roadmap de versiones

---

## 🎯 PRÓXIMOS PASOS

### Si acabas de descargar:
1. ```bash
   python main.py
   ```
2. Lee [INICIO_RAPIDO.md](INICIO_RAPIDO.md)

### Si quieres desarrollar:
1. Lee [DESARROLLO.md](DESARROLLO.md)
2. Entiende la [ESTRUCTURA.md](ESTRUCTURA.md)
3. Consulta [ROADMAP.md](ROADMAP.md) para qué hacer

### Si encontraste un error:
1. Revisa [VERIFICACION.md](VERIFICACION.md)
2. Limpia caché: `python -c "import pathlib; [p.unlink() for p in pathlib.Path('.').rglob('*.pyc')]"`
3. Vuelve a ejecutar: `python main.py`

---

## 📊 ESTADÍSTICAS DEL PROYECTO

| Métrica | Valor |
|---------|-------|
| Líneas de código | ~1,250 |
| Archivos Python | 15+ |
| Tablas de BD | 10 |
| Modelos | 4 implementados, 6 diseñados |
| Vistas | 2 completas, 8 planificadas |
| Documentación | 6 archivos |
| Usuarios de prueba | 2 precargados |
| Versión actual | 1.0 |

---

## 🏪 PANADERÍA - CONTEXTO DEL NEGOCIO

Este sistema está diseñado para una panadería que necesita:

- ✅ Vender productos rápidamente (TPV)
- ✅ Controlar stock de pan y bollería
- ✅ Gestionar materia prima (harina, levadura, etc)
- ✅ Registrar producción diaria
- ✅ Distribuir productos a clientes/tiendas
- ✅ Generar reportes de ventas

---

## 🎉 ¡AHORA ESTÁS LISTO!

**Para comenzar:**
```bash
python main.py
```

**Para entender como funciona:**
- Lee [README.md](README.md)

**Para desarrollar:**
- Lee [DESARROLLO.md](DESARROLLO.md)

---

**Versión**: 1.0 | **Año**: 2026 | **Licencia**: [Tu licencia]

¡Bienvenido al Sistema de Gestión de Panadería! 🥖🥐🍞
