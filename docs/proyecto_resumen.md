# Resumen del Proyecto NovaStock

Documento base para la elaboración del informe académico en formato APA.

---

## Nombre del proyecto

**NovaStock** — Sistema de gestión de inventario de insumos de oficina.

## Idea de negocio

NovaStock es una pequeña empresa que necesita controlar el inventario de insumos de oficina (papelería, tecnología, aseo, cafetería, etc.). El sistema permite registrar productos, consultar el inventario almacenado y visualizar alertas básicas cuando el stock actual está por debajo del stock mínimo configurado.

## Propósito del sistema

Ofrecer una herramienta de escritorio sencilla, local y confiable para que el personal administrativo pueda gestionar el inventario sin depender de conexión a internet ni de servicios en la nube.

## Objetivo general

Desarrollar una aplicación de escritorio en Python que permita registrar, consultar y controlar productos de inventario mediante una interfaz gráfica moderna y una base de datos SQLite local.

## Objetivos específicos

1. Diseñar e implementar una interfaz gráfica de usuario con CustomTkinter.
2. Conectar la aplicación a una base de datos SQLite usando el módulo nativo `sqlite3`.
3. Implementar un formulario para registrar productos con validación de datos.
4. Insertar productos en la base de datos mediante consultas SQL parametrizadas.
5. Consultar y mostrar productos en una tabla dentro de la GUI.
6. Permitir búsqueda de productos por código, nombre, categoría o proveedor.
7. Mostrar métricas básicas del inventario (total, activos, bajo stock).
8. Organizar el código en capas (UI, servicios, repositorio, base de datos).

## Componentes GUI utilizados

La aplicación utiliza más de seis componentes de interfaz gráfica:

| Componente | Uso |
|------------|-----|
| `CTk` (ventana) | Ventana principal de la aplicación |
| `CTkFrame` | Sidebar, cards, contenedores |
| `CTkLabel` | Títulos, etiquetas, textos informativos |
| `CTkEntry` | Campos de texto del formulario y buscador |
| `CTkComboBox` | Selector de categoría de producto |
| `CTkCheckBox` | Indicador de producto activo/inactivo |
| `CTkButton` | Botones de acción (Guardar, Limpiar, Consultar, Buscar) |
| `CTkScrollbar` | Desplazamiento vertical de la tabla |
| `ttk.Treeview` | Tabla de productos registrados |
| `messagebox` | Mensajes de éxito, error e información al usuario |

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

2. **`search_products(term)`** — Busca productos cuyo código, nombre, categoría o proveedor coincidan con el término usando `LIKE`:

```sql
SELECT ... FROM products
WHERE code LIKE ? OR name LIKE ? OR category LIKE ? OR provider LIKE ?
ORDER BY created_at DESC
```

3. **`get_metrics()`** — Consultas de conteo para total de productos, productos activos y productos con stock bajo el mínimo.

Los resultados se muestran en la tabla `Treeview` y en las tarjetas de métricas de la interfaz.

## Conclusión

NovaStock cumple con los requisitos del proyecto de Programación Avanzada: es una aplicación de escritorio en Python con interfaz gráfica, conexión a base de datos SQL, formulario de registro, inserción y consulta de datos desde la GUI, y código organizado por capas. El sistema es funcional, fácil de ejecutar con `python main.py` y adecuado para demostración en video explicativo del flujo de registro y consulta de productos.

---

*Proyecto desarrollado para ACA — Programación Avanzada.*
