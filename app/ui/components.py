"""Componentes reutilizables de la interfaz."""

import customtkinter as ctk

from app.config import COLORS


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
