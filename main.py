"""Punto de entrada de la aplicación NovaStock."""

from app.database import init_database
from app.ui.main_window import MainWindow


def main() -> None:
    """Inicializa la base de datos y lanza la ventana principal."""
    init_database()
    app = MainWindow()
    app.mainloop()


if __name__ == "__main__":
    main()
