"""Configuración global de la aplicación NovaStock."""

from pathlib import Path

# Directorio raíz del proyecto (novastock-desktop/)
BASE_DIR = Path(__file__).resolve().parent.parent

# Ruta de la base de datos SQLite
DB_PATH = BASE_DIR / "data" / "novastock.db"

# Dimensiones de la ventana principal
WINDOW_WIDTH = 1180
WINDOW_HEIGHT = 720
MIN_WINDOW_WIDTH = 960
MIN_WINDOW_HEIGHT = 500

# Categorías disponibles para productos
CATEGORIES = [
    "Papelería",
    "Tecnología",
    "Aseo",
    "Cafetería",
    "Oficina",
    "Otro",
]

# Paleta de colores
COLORS = {
    "background": "#0F172A",
    "surface": "#111827",
    "card": "#1E293B",
    "primary": "#6366F1",
    "primary_hover": "#4F46E5",
    "success": "#10B981",
    "warning": "#F59E0B",
    "danger": "#EF4444",
    "text": "#F8FAFC",
    "text_disabled_on_accent": "#E2E8F0",
    "muted": "#94A3B8",
    "border": "#334155",
}
