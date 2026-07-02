"""Componentes reutilizables de la interfaz."""

import customtkinter as ctk

from app.config import COLORS


def bind_disabled_cursor(button: ctk.CTkButton) -> None:
    """Muestra cursor de bloqueo al pasar el mouse sobre un botón deshabilitado."""

    def on_enter(_event) -> None:
        if button.cget("state") == "disabled":
            button.configure(cursor="no")

    def on_leave(_event) -> None:
        if button.cget("state") == "disabled":
            button.configure(cursor="arrow")

    button.bind("<Enter>", on_enter, add="+")
    button.bind("<Leave>", on_leave, add="+")


class MetricCard(ctk.CTkFrame):
    """Tarjeta de métrica con título y valor numérico."""

    def __init__(
        self,
        master,
        title: str,
        value: str = "0",
        accent_color: str | None = None,
        **kwargs,
    ) -> None:
        super().__init__(
            master,
            fg_color=COLORS["card"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"],
            **kwargs,
        )

        self._accent = accent_color or COLORS["primary"]

        self._title_label = ctk.CTkLabel(
            self,
            text=title,
            font=ctk.CTkFont(size=13),
            text_color=COLORS["muted"],
            anchor="w",
        )
        self._title_label.pack(fill="x", padx=16, pady=(14, 4))

        self._value_label = ctk.CTkLabel(
            self,
            text=value,
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=self._accent,
            anchor="w",
        )
        self._value_label.pack(fill="x", padx=16, pady=(0, 14))

    def set_value(self, value: str) -> None:
        """Actualiza el valor mostrado en la tarjeta."""
        self._value_label.configure(text=value)
