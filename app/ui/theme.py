"""Configuración visual y tema de la aplicación."""

import tkinter.ttk as ttk

import customtkinter as ctk

from app.config import COLORS


def setup_theme() -> None:
    """Configura el modo oscuro de CustomTkinter y estilos de Treeview."""
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")


def configure_treeview_style() -> ttk.Style:
    """Aplica estilos oscuros al Treeview de ttk."""
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Nova.Treeview",
        background=COLORS["card"],
        foreground=COLORS["text"],
        fieldbackground=COLORS["card"],
        borderwidth=0,
        rowheight=28,
        font=("Segoe UI", 10),
    )
    style.configure(
        "Nova.Treeview.Heading",
        background=COLORS["surface"],
        foreground=COLORS["text"],
        borderwidth=0,
        font=("Segoe UI", 10, "bold"),
    )
    style.map(
        "Nova.Treeview",
        background=[("selected", COLORS["primary"])],
        foreground=[("selected", COLORS["text"])],
    )
    style.map(
        "Nova.Treeview.Heading",
        background=[("active", COLORS["border"])],
    )

    return style
