# NovaStock

Aplicación de escritorio para la gestión de inventario de insumos de oficina. Desarrollada como proyecto universitario de Programación Avanzada (ACA).

## Descripción

NovaStock permite registrar productos, consultar el inventario almacenado en SQLite, buscar por código, nombre, categoría o proveedor, y visualizar alertas básicas cuando el stock actual está por debajo del stock mínimo.

## Tecnologías usadas

- **Python 3.11+**
- **CustomTkinter** — interfaz gráfica moderna
- **Tkinter/ttk Treeview** — tabla de productos
- **SQLite** — base de datos local
- **sqlite3** — módulo nativo de Python para conexión SQL

## Requisitos

- Python 3.11 o superior
- pip (gestor de paquetes de Python)

## Instalación

1. Clona o descarga el proyecto.
2. Abre una terminal en la carpeta `novastock-desktop`.
3. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
python main.py
```

La aplicación creará automáticamente la base de datos en `data/novastock.db` si no existe.

## Estructura de carpetas

```
novastock-desktop/
├── main.py
├── requirements.txt
├── README.md
├── app/
│   ├── config.py
│   ├── database.py
│   ├── models/
│   │   └── product.py
│   ├── repositories/
│   │   └── product_repository.py
│   ├── services/
│   │   └── product_service.py
│   ├── ui/
│   │   ├── main_window.py
│   │   ├── theme.py
│   │   └── components.py
│   └── utils/
│       └── validators.py
├── data/
│   └── novastock.db (generado al ejecutar)
└── docs/
    ├── database_schema.sql
    └── proyecto_resumen.md
```

## Funcionalidades

- Registrar productos con validación de campos
- Consultar todos los productos registrados
- Buscar productos por código, nombre, categoría o proveedor
- Mostrar productos en una tabla con estado (Activo, Inactivo, Bajo stock)
- Métricas de inventario: total, activos y bajo stock
- Interfaz moderna en modo oscuro

## Base de datos

La aplicación usa SQLite con una tabla `products` que almacena:

- Código, nombre, categoría, proveedor
- Stock actual y stock mínimo
- Precio unitario
- Estado activo/inactivo
- Fecha de creación

El esquema completo está en `docs/database_schema.sql`. La base de datos se crea automáticamente en `data/novastock.db` al iniciar la aplicación.

## Arquitectura

El proyecto sigue una arquitectura simple por capas:

- **UI** — presentación y eventos (`app/ui/`)
- **Servicios** — lógica de negocio y validación (`app/services/`, `app/utils/`)
- **Repositorio** — acceso a datos con SQL parametrizado (`app/repositories/`)
- **Base de datos** — conexión y esquema (`app/database.py`)

## Autor

Proyecto universitario — ACA Programación Avanzada
