# Sistema de Gestión de Panadería

## Descripción
Aplicación de escritorio en Python usando Tkinter y SQLite para gestionar una panadería. Incluye módulos de ventas (TPV), control de stock de productos, manejo de materia prima, producción, distribución y sistema de login con roles.

## Características

### 🔐 Sistema de Login con Roles
- **Administrador**: Acceso completo a todos los módulos
- **Vendedor**: Acceso restringido solo al módulo de ventas

### 📊 Módulos Disponibles

#### Ventas (TPV)
- Selección rápida de productos
- Generación de tickets
- Descuento automático del stock
- Aplicación de descuentos manuales

#### Stock de Productos
- Gestión de pan, bollería, bebidas y otros productos
- Control de stock mínimo
- Alertas de bajo stock

#### Stock de Materia Prima
- Control de harina, levadura, sal, aceite, azúcar, huevos, mantequilla y más
- Gestión de proveedores
- Seguimiento de costos

#### Producción
- Creación de recetas
- Fabricación de productos
- Descuento automático de materia prima
- Aumento de stock de productos finales

#### Distribución
- Registro de entregas
- Seguimiento de envíos
- Control de clientes y tiendas

#### Administración
- Gestión de usuarios
- Reportes de ventas, stock y producción
- Auditoría de cambios

## Estructura del Proyecto

```
TFG/
├── main.py                 # Punto de entrada de la aplicación
├── database/
│   ├── __init__.py
│   ├── db_connection.py   # Conexión a SQLite
│   └── db_init.py         # Inicialización del esquema
├── models/
│   ├── __init__.py
│   ├── base_model.py      # Clase base para modelos
│   ├── usuario_model.py   # Modelo de usuarios
│   ├── producto_model.py  # Modelo de productos
│   └── venta_model.py     # Modelo de ventas
├── controllers/
│   ├── __init__.py
│   ├── login_controller.py   # Lógica de autenticación
│   └── venta_controller.py   # Lógica de ventas
├── views/
│   ├── __init__.py
│   ├── login_window.py    # Ventana de login
│   └── main_window.py     # Ventana principal
├── config/
│   ├── __init__.py
│   └── config.py          # Configuración general
├── assets/                # Imágenes y recursos
└── data/
    └── panaderia.db       # Base de datos (se crea automáticamente)
```

## Instalación

### Requisitos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clonar o descargar el proyecto**
```bash
cd "TFG"
```

2. **Crear un entorno virtual (recomendado)**
```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```
(Por ahora, solo se necesita Python con Tkinter incluido)

4. **Ejecutar la aplicación**
```bash
python main.py
```

## Uso

### Login
Al iniciar la aplicación, se mostrará una ventana de login.

**Usuarios de prueba:**
- Usuario: `admin` | Contraseña: `admin123` (Administrador)
- Usuario: `vendedor` | Contraseña: `vendedor123` (Vendedor)

### Interfaz Principal
Una vez autenticado, tendrá acceso a:
- **Menú superior**: Acceso rápido a todas las funciones
- **Menú lateral**: Navegación entre módulos
- **Área de contenido**: Interfaz del módulo seleccionado

## Base de Datos

### Tablas principales
- **usuarios**: Datos de usuarios y credenciales
- **productos**: Productos vendidos (pan, bollería, bebidas, etc)
- **materia_prima**: Ingredientes y insumos
- **recetas**: Fórmulas de producción
- **produccion**: Registro de fabricación
- **ventas**: Tickets de venta
- **detalle_ventas**: Líneas de cada ticket
- **distribuciones**: Entregas de productos
- **detalle_distribuciones**: Productos en cada distribución
- **movimientos_stock**: Auditoría de cambios de stock

### Inicialización automática
La base de datos se crea automáticamente al ejecutar la aplicación por primera vez.

## Módulos en Desarrollo

Los siguientes módulos están preparados en la estructura pero requieren implementación de la interfaz gráfica:

- [ ] Implementar TPV completo
- [ ] Gestión de productos con tabla interactiva
- [ ] Gestión de materia prima
- [ ] Módulo de producción
- [ ] Módulo de distribución
- [ ] Gestión de usuarios
- [ ] Sistema de reportes
- [ ] Exportación a Excel/PDF

## Arquitectura MVC

El proyecto sigue una arquitectura **Model-View-Controller (MVC)**:

- **Models** (`models/`): Acceso a datos y lógica de base de datos
- **Controllers** (`controllers/`): Lógica de negocio e intermediarios
- **Views** (`views/`): Interfaces gráficas con Tkinter

Esta estructura facilita:
- Mantenimiento del código
- Testing unitario
- Escalabilidad
- Reutilización de componentes

## Cronograma del Proyecto

```mermaid
gantt
    title Cronograma del Proyecto - Sistema de Gestión de Panadería
    dateFormat YYYY-MM-DD
    
    section Análisis
    Análisis de Requisitos           :a1, 2025-09-01, 30d
    Diseño de Base de Datos          :a2, after a1, 20d
    Diseño de Arquitectura           :a3, after a2, 25d
    
    section Desarrollo Backend
    Estructuras Base y Modelos       :b1, after a3, 30d
    Sistema de Autenticación         :b2, after b1, 20d
    Controllers y Lógica de Negocio  :b3, after b2, 35d
    Integración de Base de Datos     :b4, after b3, 15d
    
    section Desarrollo Frontend
    Interfaz de Login                :c1, after b1, 25d
    Interfaz Principal               :c2, after c1, 30d
    Módulo de Ventas (TPV)           :c3, after c2, 25d
    Módulos de Stock                 :c4, after c3, 30d
    Módulos de Producción            :c5, after c4, 25d
    Módulo de Distribución           :c6, after c5, 25d
    
    section Testing y QA
    Testing Unitario                 :d1, 2026-01-15, 25d
    Testing de Integración           :d2, after d1, 20d
    Testing de Aceptación            :d3, after d2, 20d
    
    section Documentación y Entrega
    Documentación Técnica            :e1, 2026-02-01, 20d
    Manual de Usuario                :e2, after e1, 15d
    Preparación de Entrega           :e3, after e2, 10d
    Presentación Final y Defensa     :crit, e4, 2026-03-01, 1d
```

## Funcionalidades de Seguridad

- Sistema de roles para control de acceso
- Gestión de sesiones
- Validación de credenciales
- Transacciones en base de datos
- Auditoría de movimientos de stock

## Próximas Mejoras

- Sistema de respaldo automático de base de datos
- Exportación de reportes a PDF/Excel
- Interfaz mejorada con temas personalizables
- Sincronización en red
- API REST para integración
- Aplicación móvil complementaria

## Licencia

Este proyecto es de código abierto.

## Autor

Desarrollado para TFG (Trabajo Fin de Grado) - 2026

## Soporte

Para reportar errores o sugerencias, contactar al desarrollador.

---

**Versión**: 1.0  
**Última actualización**: Febrero 2026
