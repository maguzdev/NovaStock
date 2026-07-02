# NovaStock

Aplicación de escritorio para la gestión de inventario de insumos de oficina. Desarrollada como proyecto universitario de Programación Avanzada (ACA).

## Descripción

NovaStock permite registrar, editar y eliminar productos; consultar el inventario almacenado en SQLite; buscar por código, nombre, categoría o proveedor; y visualizar alertas básicas cuando el stock actual está por debajo del stock mínimo.

La interfaz incluye un sidebar con identidad de marca, un área principal con scroll vertical y secciones independientes para el formulario, la búsqueda y la tabla de productos.

## Tecnologías usadas

- **Python 3.11+**
- **CustomTkinter** — interfaz gráfica moderna (ventana, frames, formulario, sidebar, scroll)
- **Tkinter/ttk Treeview** — tabla de productos con estilos personalizados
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

La ventana principal tiene un tamaño inicial de 1180×720 px y un tamaño mínimo de 960×500 px. El contenido central es desplazable verticalmente para adaptarse a ventanas más pequeñas.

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

### Gestión de productos

- Registrar productos con validación de campos
- Editar productos existentes reutilizando el mismo formulario de registro
- Eliminar productos de forma permanente con diálogo de confirmación
- Limpiar el formulario y salir del modo edición con el botón **Limpiar**

### Consulta e inventario

- Consultar todos los productos registrados
- Buscar productos por código, nombre, categoría o proveedor
- Mostrar productos en una tabla con estado (Activo, Inactivo, Bajo stock)
- Métricas de inventario: total, activos y bajo stock

### Interfaz

- Sidebar con logotipo horizontal (ícono **NS** + nombre **NovaStock**) y navegación simplificada
- Área principal con scroll vertical (`CTkScrollableFrame`)
- Secciones separadas: formulario, búsqueda y tabla
- Botones **Editar** y **Eliminar** habilitados solo al seleccionar un producto en la tabla
- Indicador visual de cursor bloqueado en botones deshabilitados
- Tema oscuro con paleta de colores centralizada en `app/config.py`

## Uso rápido

| Acción | Cómo hacerlo |
|--------|--------------|
| Registrar | Completa el formulario y pulsa **Guardar producto** |
| Editar | Selecciona un producto en la tabla y pulsa **Editar**; modifica los campos y pulsa **Actualizar producto** |
| Eliminar | Selecciona un producto y pulsa **Eliminar**; confirma en el diálogo |
| Buscar | Escribe un término en el buscador y pulsa **Buscar** |
| Ver todo | Pulsa **Consultar todos** para restablecer la lista completa |

## Base de datos

La aplicación usa SQLite con una tabla `products` que almacena:

- Código, nombre, categoría, proveedor
- Stock actual y stock mínimo
- Precio unitario
- Estado activo/inactivo
- Fecha de creación

Operaciones soportadas:

- **INSERT** — registro de productos nuevos
- **SELECT** — listado completo, búsqueda y métricas
- **UPDATE** — modificación de productos existentes
- **DELETE** — eliminación física de productos

El esquema completo está en `docs/database_schema.sql`. La base de datos se crea automáticamente en `data/novastock.db` al iniciar la aplicación.

## Arquitectura

El proyecto sigue una arquitectura simple por capas:

- **UI** — presentación, eventos y componentes reutilizables (`app/ui/`)
  - `main_window.py` — ventana principal, sidebar, formulario, búsqueda y tabla
  - `theme.py` — tema oscuro y estilos del Treeview
  - `components.py` — tarjetas de métricas y utilidades de interfaz
- **Servicios** — lógica de negocio y validación (`app/services/`, `app/utils/`)
- **Repositorio** — acceso a datos con SQL parametrizado (`app/repositories/`)
- **Base de datos** — conexión y esquema (`app/database.py`)

## Documentación adicional

- `docs/arquitectura_paquetes.md` — guía de arquitectura: qué hace cada paquete y cómo se comunican las capas
- `docs/proyecto_resumen.md` — resumen académico del proyecto para el informe APA
- `docs/database_schema.sql` — esquema SQL de la tabla `products`

## Autor

Proyecto universitario — ACA Programación Avanzada 2026
