"""Lógica de negocio para gestión de productos."""

import sqlite3

from app.models.product import Product
from app.repositories.product_repository import ProductRepository
from app.utils.validators import validate_product


class ProductService:
    """Orquesta validación, persistencia y consultas de productos."""

    def __init__(self) -> None:
        self._repository = ProductRepository()

    def register_product(self, product: Product) -> tuple[bool, str]:
        """
        Valida e inserta un producto en la base de datos.

        Returns:
            Tupla (exito, mensaje).
        """
        is_valid, error_msg = validate_product(product)
        if not is_valid:
            return False, error_msg

        try:
            self._repository.create_product(product)
            return True, "Producto guardado correctamente."
        except sqlite3.IntegrityError:
            return False, "El código del producto ya existe. Usa un código diferente."
        except sqlite3.Error:
            return False, "Error de conexión con la base de datos. Intenta de nuevo."
        except Exception:
            return False, "Ocurrió un error inesperado. Intenta de nuevo."

    def get_product_by_id(self, product_id: int) -> Product | None:
        """Obtiene un producto por su ID."""
        try:
            return self._repository.get_product_by_id(product_id)
        except sqlite3.Error:
            return None

    def update_product(self, product: Product) -> tuple[bool, str]:
        """
        Valida y actualiza un producto existente en la base de datos.

        Returns:
            Tupla (exito, mensaje).
        """
        if not isinstance(product.id, int) or product.id <= 0:
            return False, "Identificador de producto no válido."

        try:
            existing = self._repository.get_product_by_id(product.id)
            if existing is None:
                return False, "El producto no existe o ya fue eliminado."

            is_valid, error_msg = validate_product(product)
            if not is_valid:
                return False, error_msg

            updated = self._repository.update_product(product)
            if updated:
                return True, "Producto actualizado correctamente."
            return False, "El producto no existe o ya fue eliminado."
        except sqlite3.IntegrityError:
            return False, "El código del producto ya existe. Usa un código diferente."
        except sqlite3.Error:
            return False, "Error de conexión con la base de datos. Intenta de nuevo."
        except Exception:
            return False, "Ocurrió un error inesperado. Intenta de nuevo."

    def delete_product(self, product_id: int) -> tuple[bool, str]:
        """
        Elimina un producto de la base de datos.

        Returns:
            Tupla (exito, mensaje).
        """
        if not isinstance(product_id, int) or product_id <= 0:
            return False, "Identificador de producto no válido."

        try:
            product = self._repository.get_product_by_id(product_id)
            if product is None:
                return False, "El producto no existe o ya fue eliminado."

            deleted = self._repository.delete_product(product_id)
            if deleted:
                return True, "Producto eliminado correctamente."
            return False, "El producto no existe o ya fue eliminado."
        except sqlite3.Error:
            return False, "Error de conexión con la base de datos. Intenta de nuevo."
        except Exception:
            return False, "Ocurrió un error inesperado. Intenta de nuevo."

    def get_all_products(self) -> list[Product]:
        """Obtiene todos los productos del inventario."""
        try:
            return self._repository.get_all_products()
        except sqlite3.Error:
            return []

    def search_products(self, term: str) -> list[Product]:
        """Busca productos por término en código, nombre, categoría o proveedor."""
        if not term or not term.strip():
            return self.get_all_products()
        try:
            return self._repository.search_products(term)
        except sqlite3.Error:
            return []

    def get_metrics(self) -> dict[str, int]:
        """Obtiene métricas del inventario."""
        try:
            return self._repository.get_metrics()
        except sqlite3.Error:
            return {"total": 0, "active": 0, "low_stock": 0}

    @staticmethod
    def get_product_status(product: Product) -> str:
        """Determina el estado visual de un producto."""
        if not product.is_active:
            return "Inactivo"
        if product.stock < product.min_stock:
            return "Bajo stock"
        return "Activo"

    @staticmethod
    def parse_form_data(
        code: str,
        name: str,
        category: str,
        provider: str,
        stock_str: str,
        min_stock_str: str,
        price_str: str,
        is_active: bool,
    ) -> tuple[Product | None, str | None]:
        """
        Convierte datos del formulario a un Product.

        Returns:
            Tupla (producto, mensaje_error). Si hay error de conversión, producto es None.
        """
        try:
            stock = int(stock_str.strip()) if stock_str.strip() else -1
        except ValueError:
            return None, "El stock debe ser un número entero mayor o igual a cero."

        try:
            min_stock = int(min_stock_str.strip()) if min_stock_str.strip() else -1
        except ValueError:
            return None, "El stock mínimo debe ser un número entero mayor o igual a cero."

        try:
            price = float(price_str.strip()) if price_str.strip() else -1
        except ValueError:
            return None, "El precio debe ser un número mayor o igual a cero."

        product = Product(
            code=code,
            name=name,
            category=category,
            provider=provider,
            stock=stock,
            min_stock=min_stock,
            price=price,
            is_active=is_active,
        )
        return product, None
