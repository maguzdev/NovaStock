# Resumen del Proyecto NovaStock

Documento base para la elaboración del informe académico en formato APA.

---

## Nombre del proyecto

**NovaStock** — Sistema de gestión de inventario de insumos de oficina.

## Idea de negocio

NovaStock es una pequeña empresa que necesita controlar el inventario de insumos de oficina (papelería, tecnología, aseo, cafetería, etc.). El sistema permite registrar, editar y eliminar productos; consultar el inventario almacenado; buscar por código, nombre, categoría o proveedor; y visualizar alertas básicas cuando el stock actual está por debajo del stock mínimo configurado.

## Propósito del sistema

Ofrecer una herramienta de escritorio sencilla, local y confiable para que el personal administrativo pueda gestionar el inventario sin depender de conexión a internet ni de servicios en la nube.

## Objetivo general

Desarrollar una aplicación de escritorio en Python que permita registrar, editar, eliminar, consultar y controlar productos de inventario mediante una interfaz gráfica moderna y una base de datos SQLite local.

## Objetivos específicos

1. Diseñar e implementar una interfaz gráfica de usuario con CustomTkinter.
2. Conectar la aplicación a una base de datos SQLite usando el módulo nativo `sqlite3`.
3. Implementar un formulario para registrar productos con validación de datos.
4. Insertar productos en la base de datos mediante consultas SQL parametrizadas.
5. Permitir la edición de productos existentes reutilizando el mismo formulario de registro.
6. Permitir la eliminación física de productos con confirmación del usuario.
7. Consultar y mostrar productos en una tabla dentro de la GUI.
8. Permitir búsqueda de productos por código, nombre, categoría o proveedor.
9. Mostrar métricas básicas del inventario (total, activos, bajo stock).
10. Organizar el código en capas (UI, servicios, repositorio, base de datos).

## Descripción de la interfaz

La ventana principal se organiza en dos zonas:

- **Sidebar lateral** — Muestra la identidad de marca (ícono **NS** y nombre **NovaStock** en disposición horizontal), un ítem de navegación (**Productos**) y el pie de página institucional.
- **Área principal** — Contiene el encabezado, las tarjetas de métricas, el formulario de registro/edición, la sección de búsqueda y la tabla de productos. Esta zona utiliza un `CTkScrollableFrame` para permitir desplazamiento vertical cuando la ventana se reduce (tamaño inicial 1180×720 px, mínimo 960×500 px).

El formulario y la búsqueda se presentan como secciones independientes dentro de tarjetas (`CTkFrame`), lo que mejora la legibilidad y la organización visual. Los botones **Editar** y **Eliminar** permanecen deshabilitados hasta que el usuario selecciona un producto en la tabla; al pasar el cursor sobre ellos en estado deshabilitado, se muestra un indicador de bloqueo.

## Flujos de uso principales

| Acción | Descripción del flujo |
|--------|------------------------|
| Registrar | El usuario completa el formulario y pulsa **Guardar producto**. El servicio valida los datos y el repositorio ejecuta un `INSERT`. |
| Editar | El usuario selecciona un producto en la tabla y pulsa **Editar**. El formulario se rellena con los datos existentes y cambia a modo edición (**Actualizar producto**). Al guardar, se ejecuta un `UPDATE`. |
| Eliminar | El usuario selecciona un producto y pulsa **Eliminar**. Tras confirmar en un diálogo, el repositorio ejecuta un `DELETE` físico del registro. |
| Buscar | El usuario ingresa un término y pulsa **Buscar**. El repositorio ejecuta una consulta `SELECT` con `LIKE` sobre código, nombre, categoría y proveedor. |
| Consultar todos | Restablece el buscador y carga la lista completa de productos ordenada por fecha de creación. |

## Componentes GUI utilizados

La aplicación utiliza más de seis componentes de interfaz gráfica:

| Componente | Uso |
|------------|-----|
| `CTk` (ventana) | Ventana principal de la aplicación |
| `CTkFrame` | Sidebar, tarjetas, contenedores de secciones |
| `CTkScrollableFrame` | Área principal con scroll vertical |
| `CTkLabel` | Títulos, etiquetas, textos informativos y métricas |
| `CTkEntry` | Campos de texto del formulario y buscador |
| `CTkComboBox` | Selector de categoría de producto |
| `CTkCheckBox` | Indicador de producto activo/inactivo |
| `CTkButton` | Acciones: Guardar, Limpiar, Buscar, Consultar todos, Editar, Eliminar |
| `CTkScrollbar` | Desplazamiento vertical de la tabla |
| `ttk.Treeview` | Tabla de productos registrados con estilos personalizados |
| `messagebox` | Mensajes de éxito, error, confirmación e información al usuario |

Componentes reutilizables definidos en `app/ui/components.py`:

- **`MetricCard`** — Tarjeta para mostrar métricas del inventario (total, activos, bajo stock).
- **`bind_disabled_cursor`** — Utilidad que muestra cursor de bloqueo en botones deshabilitados.

El tema oscuro y los estilos del Treeview se centralizan en `app/ui/theme.py`. La paleta de colores se define en `app/config.py`.

## Arquitectura del proyecto

El código se organiza en capas con responsabilidades separadas:

| Capa | Ubicación | Responsabilidad |
|------|-----------|-----------------|
| UI | `app/ui/` | Presentación, eventos y componentes visuales |
| Servicios | `app/services/`, `app/utils/` | Lógica de negocio, validación y parseo de formulario |
| Repositorio | `app/repositories/` | Acceso a datos con SQL parametrizado |
| Base de datos | `app/database.py` | Conexión, inicialización y esquema |
| Modelos | `app/models/` | Representación de entidades (`Product`) |

## Explicación de la conexión a base de datos

La aplicación utiliza SQLite como motor de base de datos local. El archivo `app/database.py` gestiona la conexión mediante el módulo nativo `sqlite3` de Python:

1. Al iniciar la aplicación, se ejecuta `init_database()`, que crea la carpeta `data/` si no existe.
2. Se crea o verifica la existencia del archivo `data/novastock.db`.
3. Se ejecuta el script SQL para crear la tabla `products` y los índices si no existen.
4. El repositorio (`product_repository.py`) obtiene conexiones mediante `get_connection()` y ejecuta consultas parametrizadas con placeholders `?` para evitar inyección SQL.

La ruta de la base de datos se configura en `app/config.py` como `data/novastock.db` relativa al directorio del proyecto.

## Operaciones INSERT implementadas

El método `create_product(product)` en el repositorio inserta un nuevo producto:

```sql
INSERT INTO products
    (code, name, category, provider, stock, min_stock, price, is_active, created_at)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
```

Los valores se pasan como tupla de parámetros, nunca concatenados en la cadena SQL. Antes de insertar, el servicio valida los campos y maneja errores como código duplicado (`IntegrityError`).

## Operaciones SELECT implementadas

1. **`get_all_products()`** — Obtiene todos los productos ordenados por fecha de creación descendente.

2. **`get_product_by_id(product_id)`** — Obtiene un producto por su identificador. Se utiliza en los flujos de edición y eliminación.

3. **`search_products(term)`** — Busca productos cuyo código, nombre, categoría o proveedor coincidan con el término usando `LIKE`:

```sql
SELECT ... FROM products
WHERE code LIKE ? OR name LIKE ? OR category LIKE ? OR provider LIKE ?
ORDER BY created_at DESC
```

4. **`get_metrics()`** — Consultas de conteo para total de productos, productos activos y productos con stock bajo el mínimo.

Los resultados se muestran en la tabla `Treeview` y en las tarjetas de métricas de la interfaz. Cada fila refleja un estado visual: **Activo**, **Inactivo** o **Bajo stock**, determinado por el servicio según el campo `is_active` y la comparación entre `stock` y `min_stock`.

## Operaciones UPDATE implementadas

El método `update_product(product)` en el repositorio modifica un producto existente:

```sql
UPDATE products
SET code = ?, name = ?, category = ?, provider = ?,
    stock = ?, min_stock = ?, price = ?, is_active = ?
WHERE id = ?
```

Antes de actualizar, el servicio verifica que el producto exista, valida los campos del formulario y maneja conflictos de código duplicado. La interfaz reutiliza el mismo formulario de registro, cambiando su título y el texto del botón de guardado cuando entra en modo edición.

## Operaciones DELETE implementadas

El método `delete_product(product_id)` en el repositorio elimina físicamente un producto:

```sql
DELETE FROM products WHERE id = ?
```

La eliminación requiere confirmación explícita del usuario mediante un cuadro de diálogo (`messagebox.askyesno`). Si el producto ya no existe, el servicio retorna un mensaje de error descriptivo.

## Validación de datos

La validación de campos se centraliza en `app/utils/validators.py` y es invocada por `ProductService` antes de insertar o actualizar. Se verifican, entre otros aspectos:

- Campos obligatorios (código, nombre, categoría).
- Valores numéricos no negativos para stock, stock mínimo y precio.
- Unicidad del código de producto (mediante restricción `UNIQUE` en la base de datos).

## Conclusión

NovaStock cumple con los requisitos del proyecto de Programación Avanzada: es una aplicación de escritorio en Python con interfaz gráfica moderna, conexión a base de datos SQL, formulario de registro con validación, operaciones CRUD completas (crear, leer, actualizar y eliminar) desde la GUI, búsqueda de productos, métricas de inventario y código organizado por capas. El sistema es funcional, fácil de ejecutar con `python main.py` y adecuado para demostración en video explicativo de los flujos de registro, edición, eliminación y consulta de productos.

---

*Proyecto desarrollado para ACA — Programación Avanzada 2026.*
