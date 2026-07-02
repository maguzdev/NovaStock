"""Validaciones de datos para productos."""

from app.models.product import Product


def validate_product(product: Product) -> tuple[bool, str | None]:
    """
    Valida los campos de un producto antes de guardarlo.

    Returns:
        Tupla (es_valido, mensaje_error). Si es válido, mensaje_error es None.
    """
    if not product.code or not product.code.strip():
        return False, "El código es obligatorio y debe tener al menos 3 caracteres."

    if len(product.code.strip()) < 3:
        return False, "El código es obligatorio y debe tener al menos 3 caracteres."

    if not product.name or not product.name.strip():
        return False, "El nombre es obligatorio y debe tener al menos 3 caracteres."

    if len(product.name.strip()) < 3:
        return False, "El nombre es obligatorio y debe tener al menos 3 caracteres."

    if not product.category or not product.category.strip():
        return False, "La categoría es obligatoria."

    if not isinstance(product.stock, int) or product.stock < 0:
        return False, "El stock debe ser un número entero mayor o igual a cero."

    if not isinstance(product.min_stock, int) or product.min_stock < 0:
        return False, "El stock mínimo debe ser un número entero mayor o igual a cero."

    if not isinstance(product.price, (int, float)) or product.price < 0:
        return False, "El precio debe ser un número mayor o igual a cero."

    return True, None
