"""Repositorio de acceso a datos para productos."""

from datetime import datetime

from app.database import get_connection
from app.models.product import Product

SELECT_COLUMNS = """
    id, code, name, category, provider, stock, min_stock, price, is_active, created_at
"""


class ProductRepository:
    """Operaciones SQL parametrizadas sobre la tabla products."""

    def create_product(self, product: Product) -> int:
        """
        Inserta un nuevo producto en la base de datos.

        Returns:
            El ID del producto insertado.
        """
        created_at = datetime.now().isoformat()
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO products
                    (code, name, category, provider, stock, min_stock, price, is_active, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    product.code.strip(),
                    product.name.strip(),
                    product.category.strip(),
                    product.provider.strip() if product.provider else None,
                    product.stock,
                    product.min_stock,
                    product.price,
                    1 if product.is_active else 0,
                    created_at,
                ),
            )
            conn.commit()
            return cursor.lastrowid

    def get_product_by_id(self, product_id: int) -> Product | None:
        """Obtiene un producto por su ID o None si no existe."""
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                f"SELECT {SELECT_COLUMNS} FROM products WHERE id = ?",
                (product_id,),
            )
            row = cursor.fetchone()
        return Product.from_row(tuple(row)) if row else None

    def update_product(self, product: Product) -> bool:
        """Actualiza un producto existente. Retorna True si se modificó alguna fila."""
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE products
                SET code = ?, name = ?, category = ?, provider = ?,
                    stock = ?, min_stock = ?, price = ?, is_active = ?
                WHERE id = ?
                """,
                (
                    product.code.strip(),
                    product.name.strip(),
                    product.category.strip(),
                    product.provider.strip() if product.provider else None,
                    product.stock,
                    product.min_stock,
                    product.price,
                    1 if product.is_active else 0,
                    product.id,
                ),
            )
            conn.commit()
            return cursor.rowcount > 0

    def delete_product(self, product_id: int) -> bool:
        """Elimina un producto por su ID. Retorna True si se eliminó alguna fila."""
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
            conn.commit()
            return cursor.rowcount > 0

    def get_all_products(self) -> list[Product]:
        """Obtiene todos los productos ordenados por fecha de creación."""
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                f"SELECT {SELECT_COLUMNS} FROM products ORDER BY created_at DESC"
            )
            rows = cursor.fetchall()
        return [Product.from_row(tuple(row)) for row in rows]

    def search_products(self, term: str) -> list[Product]:
        """
        Busca productos por código, nombre, categoría o proveedor.

        Usa LIKE con parámetros para evitar inyección SQL.
        """
        pattern = f"%{term.strip()}%"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                f"""
                SELECT {SELECT_COLUMNS}
                FROM products
                WHERE code LIKE ?
                   OR name LIKE ?
                   OR category LIKE ?
                   OR provider LIKE ?
                ORDER BY created_at DESC
                """,
                (pattern, pattern, pattern, pattern),
            )
            rows = cursor.fetchall()
        return [Product.from_row(tuple(row)) for row in rows]

    def get_metrics(self) -> dict[str, int]:
        """Calcula métricas básicas del inventario."""
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM products")
            total = cursor.fetchone()[0]

            cursor.execute("SELECT COUNT(*) FROM products WHERE is_active = 1")
            active = cursor.fetchone()[0]

            cursor.execute(
                "SELECT COUNT(*) FROM products WHERE stock < min_stock"
            )
            low_stock = cursor.fetchone()[0]

        return {
            "total": total,
            "active": active,
            "low_stock": low_stock,
        }
