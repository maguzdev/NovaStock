# Pitch para videos — Arquitectura de paquetes (Punto 3)

Guion para dos personas que explican la **sección 3** de [arquitectura_paquetes.md](arquitectura_paquetes.md): *Descripción de cada paquete y módulo*.

Cada persona graba **un video** con **4 módulos**. Los textos de **Para qué sirve**, **Qué hace** y **Con quién se relaciona** son los mismos del documento de arquitectura.

---

## Reparto

| Persona | Módulos (4) | Rol en la arquitectura |
|---------|-------------|------------------------|
| **Persona 1** | Punto de entrada, Configuración global, Conexión y esquema de BD, Modelo de datos | Arranque, constantes, persistencia baja y entidades |
| **Persona 2** | Acceso a datos, Lógica de negocio, Utilidades transversales, Interfaz gráfica | SQL, reglas de negocio, validaciones y lo que ve el usuario |

**Duración sugerida por video:** 6–10 minutos (aprox. 1,5–2 min por módulo).

**Consejo general:** Antes de entrar en cada módulo, muestra brevemente el archivo o carpeta en el editor o el árbol del proyecto. Cierra cada bloque con una frase de transición hacia el siguiente.

---

## Introducción común (opcional, ~30 s)

Ambas personas pueden usar una variante de esta apertura:

> «NovaStock es una app de escritorio en Python para gestionar inventario de insumos de oficina. El código está organizado en capas: la interfaz no ejecuta SQL directamente y las reglas de negocio no dependen de cómo se vea la ventana. En este video explico [X módulos] de la arquitectura del proyecto.»

**Persona 1** sustituye *[X módulos]* por: *el arranque, la configuración, la base de datos y el modelo de datos*.

**Persona 2** sustituye *[X módulos]* por: *el acceso a datos, la lógica de negocio, las utilidades y la interfaz gráfica*.

---

# Persona 1 — Arranque, configuración, BD y modelos

**Archivos a mostrar:** `main.py`, `app/config.py`, `app/database.py`, `app/models/product.py`

**Cierre sugerido del video:**

> «Con esto queda la base del sistema: cómo arranca la app, dónde están las constantes, cómo se conecta a SQLite y cómo representamos un producto en código. El resto del flujo —consultas SQL, reglas de negocio e interfaz— lo explica [nombre de Persona 2].»

---

## 1. `main.py` — Punto de entrada

**Frase de apertura sugerida:**

> «Empezamos por el punto de entrada: el archivo que ejecutamos al abrir la aplicación.»

### Para qué sirve

Es el archivo que se ejecuta al iniciar la aplicación (`python main.py`). Su única responsabilidad es arrancar el sistema.

### Qué hace

1. Llama a `init_database()` para asegurar que exista la carpeta `data/` y la tabla `products`.
2. Crea la ventana principal (`MainWindow`) y entra en el bucle de eventos de la interfaz (`mainloop()`).

### Con quién se relaciona

- Importa `app.database` y `app.ui.main_window`.
- No contiene lógica de negocio ni SQL; solo coordina el arranque.

**Transición:** «Una vez que sabemos cómo arranca la app, veamos dónde viven las constantes globales.»

---

## 2. `app/config.py` — Configuración global

**Frase de apertura sugerida:**

> «Todas las constantes del proyecto están centralizadas en un solo módulo.»

### Para qué sirve

Centraliza todas las constantes de la aplicación en un solo lugar, evitando valores repetidos dispersos por el código.

### Qué hace

Define:

- Rutas del proyecto (`BASE_DIR`, `DB_PATH`)
- Dimensiones de la ventana (1180×720 px, mínimo 960×500 px)
- Lista de categorías de productos (Papelería, Tecnología, Aseo, etc.)
- Paleta de colores del tema oscuro (`COLORS`)

### Con quién se relaciona

- Lo usan `database.py` (ruta de la BD), `ui/` (colores y categorías) y `theme.py` (estilos visuales).
- No importa a ningún otro módulo del proyecto; es la capa más baja de configuración.

**Transición:** «Con la configuración lista, pasamos a cómo la aplicación se conecta a SQLite y crea el esquema.»

---

## 3. `app/database.py` — Conexión y esquema de base de datos

**Frase de apertura sugerida:**

> «Este módulo gestiona la persistencia a bajo nivel: conexión y estructura de la base de datos.»

### Para qué sirve

Gestiona la persistencia a bajo nivel: cómo conectarse a SQLite y qué estructura tiene la base de datos.

### Qué hace

- Define el esquema SQL de la tabla `products` y sus índices (`code`, `name`, `category`).
- Expone `get_connection()` para obtener conexiones con filas accesibles por nombre de columna.
- Expone `init_database()` para crear la carpeta `data/` y ejecutar el esquema si no existe.

### Con quién se relaciona

- Importa `DB_PATH` desde `config.py`.
- Lo usa exclusivamente `product_repository.py` para ejecutar consultas.
- La UI y los servicios **nunca** acceden a la base de datos directamente.

**Transición:** «La base de datos guarda filas; en código las representamos como objetos Python en la capa de modelos.»

---

## 4. `app/models/` — Modelos de datos

**Frase de apertura sugerida:**

> «Los modelos representan las entidades del dominio, independientes de la base de datos y de la interfaz.»

### Para qué sirve

Representa las entidades del dominio como objetos Python, independientes de la base de datos y de la interfaz.

### Qué hace

El archivo `product.py` define la clase `Product` como `@dataclass` con los campos del inventario: código, nombre, categoría, proveedor, stock, stock mínimo, precio, estado activo, ID y fecha de creación.

Incluye el método `from_row()` para convertir una fila de SQLite en un objeto `Product`, actuando como puente entre la base de datos y el resto de la aplicación.

### Con quién se relaciona

- Lo usan el repositorio (al leer datos), el servicio (al procesar reglas) y la UI (al mostrar información).
- No importa a otros módulos del proyecto.

---

# Persona 2 — Datos, negocio, utilidades e interfaz

**Archivos a mostrar:** `app/repositories/product_repository.py`, `app/services/product_service.py`, `app/utils/validators.py`, `app/ui/` (`main_window.py`, `theme.py`, `components.py`)

**Apertura sugerida (enlace con Persona 1):**

> «[Nombre de Persona 1] explicó el arranque, la configuración, la conexión a SQLite y el modelo `Product`. Ahora vemos cómo esos datos se consultan, validan, procesan y muestran al usuario.»

**Cierre sugerido del video:**

> «El flujo completo queda así: el usuario interactúa con la UI, la UI llama al servicio, el servicio valida y delega al repositorio, y el repositorio habla con SQLite. La UI nunca construye SQL; el repositorio nunca valida reglas de negocio.»

---

## 1. `app/repositories/` — Acceso a datos

**Frase de apertura sugerida:**

> «El repositorio es la capa de acceso a datos: aquí vive todo el SQL del proyecto.»

### Para qué sirve

Es la capa de acceso a datos (DAL). Encapsula todas las operaciones SQL sobre la tabla `products`.

### Qué hace

`ProductRepository` ejecuta consultas **parametrizadas** (con placeholders `?`) para:

- Crear, leer, actualizar y eliminar productos (CRUD)
- Buscar por código, nombre, categoría o proveedor (`LIKE`)
- Calcular métricas del inventario (total, activos, bajo stock)

Recibe y devuelve objetos `Product`; no valida reglas de negocio ni muestra mensajes al usuario.

### Con quién se relaciona

- Importa `database.py` y `models/product.py`.
- Lo usa `ProductService` como único consumidor.
- No conoce la interfaz gráfica.

**Transición:** «El repositorio sabe *cómo* guardar datos; el servicio decide *cuándo* y *con qué condiciones*.»

---

## 2. `app/services/` — Lógica de negocio

**Frase de apertura sugerida:**

> «El servicio es el intermediario entre la interfaz y la base de datos.»

### Para qué sirve

Orquesta las operaciones del sistema: valida datos, coordina el repositorio, maneja errores y traduce resultados en mensajes comprensibles para el usuario.

### Qué hace

`ProductService` es el intermediario entre la UI y el repositorio. Antes de guardar o actualizar, invoca las validaciones de `validators.py`. Maneja errores de SQLite (código duplicado, fallos de conexión) y devuelve tuplas `(éxito, mensaje)`.

También incluye utilidades de negocio:

- `get_product_status()` — determina si un producto está Activo, Inactivo o con Bajo stock
- `parse_form_data()` — convierte los textos del formulario en un objeto `Product`

### Con quién se relaciona

- Importa `models`, `repositories` y `utils/validators`.
- Lo usa `main_window.py` para todas las operaciones de productos.
- No ejecuta SQL ni construye widgets de interfaz.

**Transición:** «Antes de persistir, el servicio delega las validaciones a un módulo reutilizable.»

---

## 3. `app/utils/` — Utilidades transversales

**Frase de apertura sugerida:**

> «Las utilidades agrupan funciones que varias capas necesitan, sin pertenecer a una sola.»

### Para qué sirve

Contiene funciones reutilizables que no pertenecen a una capa específica, pero que varias partes del sistema necesitan.

### Qué hace

`validators.py` define `validate_product()`, que verifica antes de guardar:

- Campos obligatorios (código, nombre, categoría) con longitud mínima
- Valores numéricos no negativos (stock, stock mínimo, precio)

Devuelve `(True, None)` si es válido o `(False, mensaje_de_error)` si no lo es.

### Con quién se relaciona

- Importa `models/product.py`.
- Lo invoca `ProductService` antes de insertar o actualizar.
- Es independiente de la UI y de SQLite.

**Transición:** «Por último, todo lo que el usuario ve e interactúa está en la capa de interfaz gráfica.»

---

## 4. `app/ui/` — Interfaz gráfica

**Frase de apertura sugerida:**

> «La UI es la capa de presentación: ventana, formularios, tabla, botones y mensajes.»

### Para qué sirve

Todo lo que el usuario ve e interactúa: ventana, formularios, tabla, botones, métricas y mensajes.

### Qué hace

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

### Con quién se relaciona

- `main_window.py` importa `ProductService`, `config`, `theme` y `components`.
- `theme.py` y `components.py` importan `config`.
- La UI **no** importa repositorios ni `database.py` directamente.

---

## Checklist antes de grabar

- [ ] Tener el proyecto abierto en el editor con el árbol de carpetas visible
- [ ] Coordinar nombres en las transiciones entre videos (Persona 1 ↔ Persona 2)
- [ ] Persona 1: mostrar `main.py` → `config.py` → `database.py` → `models/product.py`
- [ ] Persona 2: mostrar `repositories/` → `services/` → `utils/` → `ui/`
- [ ] Opcional: mostrar el diagrama de la sección 2 de [arquitectura_paquetes.md](arquitectura_paquetes.md) al inicio o al cierre

---

*Proyecto desarrollado para ACA — Programación Avanzada 2026.*
