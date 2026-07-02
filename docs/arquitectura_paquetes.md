# Arquitectura de paquetes — NovaStock

Guía de referencia para entender **qué hace cada parte del código**, **por qué existe** y **cómo se comunican entre sí**. Orientada a explicar el proyecto al profesor y compañeros de ACA — Programación Avanzada 2026.

Para instalación, uso de la aplicación e informe académico completo, consulta también:

- [README.md](../README.md) — instalación y uso
- [proyecto_resumen.md](proyecto_resumen.md) — informe académico con flujos CRUD y SQL detallado
- [database_schema.sql](database_schema.sql) — esquema de la tabla `products`

---

## 1. Introducción

**NovaStock** es una aplicación de escritorio en Python para gestionar el inventario de insumos de oficina. El código está organizado en **capas con responsabilidades separadas**: la interfaz gráfica no ejecuta SQL directamente, y las reglas de negocio no dependen de cómo se vea la ventana.

Esta separación facilita:

- Entender el proyecto por partes (cada carpeta tiene un rol claro)
- Modificar una capa sin romper las demás (por ejemplo, cambiar la UI sin tocar las consultas SQL)
- Explicar el sistema en una presentación siguiendo un flujo lógico de arriba hacia abajo

### Árbol de carpetas del código

```
novastock-desktop/
├── main.py                    # Punto de entrada
├── requirements.txt
├── app/
│   ├── config.py              # Configuración global
│   ├── database.py            # Conexión y esquema SQLite
│   ├── models/
│   │   └── product.py         # Entidad Product
│   ├── repositories/
│   │   └── product_repository.py   # Consultas SQL
│   ├── services/
│   │   └── product_service.py      # Lógica de negocio
│   ├── ui/
│   │   ├── main_window.py     # Ventana principal
│   │   ├── theme.py           # Tema visual
│   │   └── components.py      # Componentes reutilizables
│   └── utils/
│       └── validators.py      # Validaciones de datos
├── data/
│   └── novastock.db           # Base de datos (se crea al ejecutar)
└── docs/
    ├── arquitectura_paquetes.md
    ├── proyecto_resumen.md
    └── database_schema.sql
```

En total hay **11 archivos Python** bajo `app/` más `main.py` en la raíz.

---

## 2. Diagrama de arquitectura general

Las flechas indican la dirección de las dependencias (quién importa a quién):

```mermaid
flowchart TB
    main["main.py"]
    ui["app/ui/"]
    services["app/services/"]
    utils["app/utils/"]
    repo["app/repositories/"]
    models["app/models/"]
    db["app/database.py"]
    config["app/config.py"]

    main --> db
    main --> ui
    ui --> services
    ui --> config
    services --> repo
    services --> utils
    services --> models
    repo --> db
    repo --> models
    db --> config
```

**Regla general:** las capas superiores dependen de las inferiores, nunca al revés. La UI habla con el servicio; el servicio habla con el repositorio; el repositorio habla con la base de datos.

---

## 3. Descripción de cada paquete y módulo

Cada sección responde tres preguntas: **para qué sirve**, **qué hace** y **con quién se relaciona**.

---

### `main.py` — Punto de entrada

**Para qué sirve**
Es el archivo que se ejecuta al iniciar la aplicación (`python main.py`). Su única responsabilidad es arrancar el sistema.

**Qué hace**
1. Llama a `init_database()` para asegurar que exista la carpeta `data/` y la tabla `products`.
2. Crea la ventana principal (`MainWindow`) y entra en el bucle de eventos de la interfaz (`mainloop()`).

**Con quién se relaciona**
- Importa `app.database` y `app.ui.main_window`.
- No contiene lógica de negocio ni SQL; solo coordina el arranque.

---

### `app/config.py` — Configuración global

**Para qué sirve**
Centraliza todas las constantes de la aplicación en un solo lugar, evitando valores repetidos dispersos por el código.

**Qué hace**
Define:
- Rutas del proyecto (`BASE_DIR`, `DB_PATH`)
- Dimensiones de la ventana (1180×720 px, mínimo 960×500 px)
- Lista de categorías de productos (Papelería, Tecnología, Aseo, etc.)
- Paleta de colores del tema oscuro (`COLORS`)

**Con quién se relaciona**
- Lo usan `database.py` (ruta de la BD), `ui/` (colores y categorías) y `theme.py` (estilos visuales).
- No importa a ningún otro módulo del proyecto; es la capa más baja de configuración.

---

### `app/database.py` — Conexión y esquema de base de datos

**Para qué sirve**
Gestiona la persistencia a bajo nivel: cómo conectarse a SQLite y qué estructura tiene la base de datos.

**Qué hace**
- Define el esquema SQL de la tabla `products` y sus índices (`code`, `name`, `category`).
- Expone `get_connection()` para obtener conexiones con filas accesibles por nombre de columna.
- Expone `init_database()` para crear la carpeta `data/` y ejecutar el esquema si no existe.

**Con quién se relaciona**
- Importa `DB_PATH` desde `config.py`.
- Lo usa exclusivamente `product_repository.py` para ejecutar consultas.
- La UI y los servicios **nunca** acceden a la base de datos directamente.

---

### `app/models/` — Modelos de datos

**Para qué sirve**
Representa las entidades del dominio como objetos Python, independientes de la base de datos y de la interfaz.

**Qué hace**
El archivo `product.py` define la clase `Product` como `@dataclass` con los campos del inventario: código, nombre, categoría, proveedor, stock, stock mínimo, precio, estado activo, ID y fecha de creación.

Incluye el método `from_row()` para convertir una fila de SQLite en un objeto `Product`, actuando como puente entre la base de datos y el resto de la aplicación.

**Con quién se relaciona**
- Lo usan el repositorio (al leer datos), el servicio (al procesar reglas) y la UI (al mostrar información).
- No importa a otros módulos del proyecto.

---

### `app/repositories/` — Acceso a datos

**Para qué sirve**
Es la capa de acceso a datos (DAL). Encapsula todas las operaciones SQL sobre la tabla `products`.

**Qué hace**
`ProductRepository` ejecuta consultas **parametrizadas** (con placeholders `?`) para:
- Crear, leer, actualizar y eliminar productos (CRUD)
- Buscar por código, nombre, categoría o proveedor (`LIKE`)
- Calcular métricas del inventario (total, activos, bajo stock)

Recibe y devuelve objetos `Product`; no valida reglas de negocio ni muestra mensajes al usuario.

**Con quién se relaciona**
- Importa `database.py` y `models/product.py`.
- Lo usa `ProductService` como único consumidor.
- No conoce la interfaz gráfica.

---

### `app/services/` — Lógica de negocio

**Para qué sirve**
Orquesta las operaciones del sistema: valida datos, coordina el repositorio, maneja errores y traduce resultados en mensajes comprensibles para el usuario.

**Qué hace**
`ProductService` es el intermediario entre la UI y el repositorio. Antes de guardar o actualizar, invoca las validaciones de `validators.py`. Maneja errores de SQLite (código duplicado, fallos de conexión) y devuelve tuplas `(éxito, mensaje)`.

También incluye utilidades de negocio:
- `get_product_status()` — determina si un producto está Activo, Inactivo o con Bajo stock
- `parse_form_data()` — convierte los textos del formulario en un objeto `Product`

**Con quién se relaciona**
- Importa `models`, `repositories` y `utils/validators`.
- Lo usa `main_window.py` para todas las operaciones de productos.
- No ejecuta SQL ni construye widgets de interfaz.

---

### `app/utils/` — Utilidades transversales

**Para qué sirve**
Contiene funciones reutilizables que no pertenecen a una capa específica, pero que varias partes del sistema necesitan.

**Qué hace**
`validators.py` define `validate_product()`, que verifica antes de guardar:
- Campos obligatorios (código, nombre, categoría) con longitud mínima
- Valores numéricos no negativos (stock, stock mínimo, precio)

Devuelve `(True, None)` si es válido o `(False, mensaje_de_error)` si no lo es.

**Con quién se relaciona**
- Importa `models/product.py`.
- Lo invoca `ProductService` antes de insertar o actualizar.
- Es independiente de la UI y de SQLite.

---

### `app/ui/` — Interfaz gráfica

**Para qué sirve**
Todo lo que el usuario ve e interactúa: ventana, formularios, tabla, botones, métricas y mensajes.

**Qué hace**
Se divide en tres archivos con roles distintos:

#### `main_window.py`
Ventana principal de la aplicación. Construye el layout completo:
- **Sidebar** con identidad de marca (ícono NS + NovaStock) y navegación
- **Área principal** con scroll: encabezado, métricas, formulario, búsqueda y tabla de productos

Gestiona los eventos del usuario (guardar, editar, eliminar, buscar, seleccionar fila) y delega toda la lógica a `ProductService`. Muestra mensajes con `messagebox`.

#### `theme.py`
Configura la apariencia visual de forma centralizada: modo oscuro de CustomTkinter y estilos personalizados del `Treeview` (tabla de productos) usando la paleta de `config.COLORS`.

#### `components.py`
Piezas reutilizables de interfaz:
- `MetricCard` — tarjeta para mostrar métricas (total, activos, bajo stock)
- `bind_disabled_cursor()` — muestra cursor de bloqueo en botones deshabilitados (Editar/Eliminar)

**Con quién se relaciona**
- `main_window.py` importa `ProductService`, `config`, `theme` y `components`.
- `theme.py` y `components.py` importan `config`.
- La UI **no** importa repositorios ni `database.py` directamente.

---

## 4. Flujo de datos entre capas

Todas las operaciones del usuario siguen el mismo patrón: **UI → Servicio → Repositorio → SQLite**. A continuación se muestra el flujo de **registrar un producto** como ejemplo representativo.

```mermaid
sequenceDiagram
    participant User as Usuario
    participant MainWindow
    participant ProductService
    participant Validators
    participant ProductRepository
    participant SQLite

    User->>MainWindow: Pulsa Guardar producto
    MainWindow->>ProductService: register_product(product)
    ProductService->>Validators: validate_product(product)
    Validators-->>ProductService: ok o error
    ProductService->>ProductRepository: create_product(product)
    ProductRepository->>SQLite: INSERT parametrizado
    SQLite-->>ProductRepository: resultado
    ProductRepository-->>ProductService: éxito
    ProductService-->>MainWindow: True, mensaje
    MainWindow-->>User: messagebox de confirmación
```

**Los demás flujos repiten el mismo patrón:**

| Operación | Ruta resumida |
|-----------|---------------|
| Editar | UI rellena formulario → `update_product()` → validar → `UPDATE` |
| Eliminar | UI confirma → `delete_product()` → verificar existencia → `DELETE` |
| Buscar | UI envía término → `search_products()` → `SELECT` con `LIKE` |
| Consultar todos | UI solicita lista → `get_all_products()` → `SELECT` completo |
| Métricas | UI al cargar → `get_metrics()` → consultas `COUNT` |

La UI nunca construye consultas SQL. El repositorio nunca decide si un dato es válido. El servicio es el punto central que une ambas responsabilidades.

---

## 5. Tabla resumen: quién hace qué

| Capa | Carpeta / archivo | Pregunta que responde |
|------|-------------------|----------------------|
| Entrada | `main.py` | ¿Cómo arranca la aplicación? |
| Configuración | `app/config.py` | ¿Dónde están las constantes globales? |
| Persistencia baja | `app/database.py` | ¿Cómo se conecta a SQLite y qué tablas existen? |
| Modelo | `app/models/` | ¿Cómo se representa un producto en código? |
| Datos | `app/repositories/` | ¿Dónde están las consultas SQL? |
| Negocio | `app/services/` | ¿Dónde están las reglas, validaciones y manejo de errores? |
| Utilidades | `app/utils/` | ¿Qué validaciones son compartidas? |
| Presentación | `app/ui/` | ¿Dónde está la interfaz gráfica? |

---

## 6. Guía para explicar en clase

Puntos clave para una exposición oral al profesor y compañeros:

1. **Separación de responsabilidades.** La ventana (`main_window.py`) solo muestra datos y captura eventos. No ejecuta SQL ni valida reglas de negocio. Eso vive en capas dedicadas.

2. **Por qué hay servicio y repositorio.** El repositorio sabe *cómo* guardar datos en SQLite. El servicio sabe *cuándo* y *con qué condiciones* guardarlos (validación, código único, mensajes de error). Si mañana se cambiara SQLite por otro motor, solo se modificaría el repositorio.

3. **Dónde tocar el código para cambios comunes:**
   - Agregar un campo al producto → `models/product.py` + `product_repository.py` + formulario en `main_window.py`
   - Cambiar una regla de validación → `utils/validators.py`
   - Cambiar colores o tamaño de ventana → `config.py`
   - Agregar una nueva consulta → `product_repository.py` + método en `product_service.py` + botón o acción en la UI

4. **Relación con los requisitos del curso:**
   - Interfaz gráfica moderna → `app/ui/` (CustomTkinter + Treeview)
   - Base de datos SQL → `app/database.py` + `app/repositories/` (SQLite con consultas parametrizadas)
   - CRUD completo → crear, leer, actualizar y eliminar productos desde la GUI
   - Validación de datos → `app/utils/validators.py` invocado por el servicio
   - Código organizado por capas → estructura de carpetas bajo `app/`

5. **Flujo de arranque en una frase:** `main.py` inicializa la base de datos, abre la ventana, y a partir de ahí todo pasa por UI → Servicio → Repositorio → SQLite.

---

*Proyecto desarrollado para ACA — Programación Avanzada 2026.*
