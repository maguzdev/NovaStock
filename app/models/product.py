"""Modelo de datos para productos del inventario."""

from dataclasses import dataclass


@dataclass
class Product:
    """Representa un producto del inventario de NovaStock."""

    code: str
    name: str
    category: str
    provider: str
    stock: int
    min_stock: int
    price: float
    is_active: bool
    id: int | None = None
    created_at: str | None = None

    @classmethod
    def from_row(cls, row: tuple) -> "Product":
        """Crea un Product a partir de una fila de la base de datos."""
        return cls(
            id=row[0],
            code=row[1],
            name=row[2],
            category=row[3],
            provider=row[4] or "",
            stock=row[5],
            min_stock=row[6],
            price=row[7],
            is_active=bool(row[8]),
            created_at=row[9],
        )
