"""Ventana principal de NovaStock."""

from tkinter import messagebox, ttk

import customtkinter as ctk

from app.config import (
    CATEGORIES,
    COLORS,
    MIN_WINDOW_HEIGHT,
    MIN_WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from app.models.product import Product
from app.services.product_service import ProductService
from app.ui.components import MetricCard, bind_disabled_cursor
from app.ui.theme import configure_treeview_style, setup_theme


class MainWindow(ctk.CTk):
    """Ventana principal con sidebar, formulario, métricas y tabla de productos."""

    def __init__(self) -> None:
        setup_theme()
        super().__init__()

        self._service = ProductService()
        self._tree_style = configure_treeview_style()
        self._editing_product_id: int | None = None

        self.title("NovaStock")
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.minsize(MIN_WINDOW_WIDTH, MIN_WINDOW_HEIGHT)
        self.configure(fg_color=COLORS["background"])

        self._build_layout()
        self._load_products()

    def _build_layout(self) -> None:
        """Construye todos los elementos de la interfaz."""
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_main_content()

    def _build_sidebar(self) -> None:
        """Crea el panel lateral izquierdo."""
        sidebar = ctk.CTkFrame(
            self,
            width=220,
            fg_color=COLORS["surface"],
            corner_radius=0,
        )
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)

        brand_row = ctk.CTkFrame(sidebar, fg_color="transparent")
        brand_row.pack(padx=20, pady=(24, 4), anchor="w")

        logo_frame = ctk.CTkFrame(
            brand_row,
            fg_color=COLORS["primary"],
            corner_radius=6,
            width=28,
            height=28,
        )
        logo_frame.pack(side="left")
        logo_frame.pack_propagate(False)
        ctk.CTkLabel(
            logo_frame,
            text="NS",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color=COLORS["text"],
        ).place(relx=0.5, rely=0.5, anchor="center")

        ctk.CTkLabel(
            brand_row,
            text="NovaStock",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color=COLORS["text"],
        ).pack(side="left", padx=(8, 0))

        ctk.CTkLabel(
            sidebar,
            text="Gestión inteligente\nde inventario",
            font=ctk.CTkFont(size=12),
            text_color=COLORS["muted"],
            justify="left",
        ).pack(padx=20, pady=(4, 24), anchor="w")

        menu_items = ["Dashboard", "Productos", "Base de datos"]
        for item in menu_items:
            btn = ctk.CTkButton(
                sidebar,
                text=item,
                anchor="w",
                fg_color="transparent",
                hover_color=COLORS["card"],
                text_color=COLORS["text"],
                font=ctk.CTkFont(size=14),
                height=36,
            )
            btn.pack(fill="x", padx=12, pady=2)

        ctk.CTkLabel(
            sidebar,
            text="ACA Programación Avanzada 2026©",
            font=ctk.CTkFont(size=11),
            text_color=COLORS["muted"],
        ).pack(side="bottom", padx=20, pady=20)

    def _build_main_content(self) -> None:
        """Crea el área principal con header, métricas, formulario, búsqueda y tabla."""
        main = ctk.CTkFrame(self, fg_color=COLORS["background"], corner_radius=0)
        main.grid(row=0, column=1, sticky="nsew", padx=(0, 0), pady=0)
        main.grid_columnconfigure(0, weight=1)
        main.grid_rowconfigure(0, weight=1)

        scroll = ctk.CTkScrollableFrame(
            main,
            fg_color="transparent",
            scrollbar_button_color=COLORS["border"],
            scrollbar_button_hover_color=COLORS["muted"],
        )
        scroll.grid(row=0, column=0, sticky="nsew")
        scroll.grid_columnconfigure(0, weight=1)

        self._build_header(scroll)
        self._build_metrics(scroll)
        self._build_form(scroll)
        self._build_search(scroll)
        self._build_table(scroll)

    def _build_header(self, parent) -> None:
        """Crea el encabezado superior."""
        header = ctk.CTkFrame(parent, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=24, pady=(20, 8))

        ctk.CTkLabel(
            header,
            text="Inventario de productos",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color=COLORS["text"],
            anchor="w",
        ).pack(fill="x")

        ctk.CTkLabel(
            header,
            text="Registra, consulta y controla productos de forma local con SQLite.",
            font=ctk.CTkFont(size=13),
            text_color=COLORS["muted"],
            anchor="w",
        ).pack(fill="x", pady=(4, 0))

    def _build_metrics(self, parent) -> None:
        """Crea las tarjetas de métricas."""
        metrics_frame = ctk.CTkFrame(parent, fg_color="transparent")
        metrics_frame.grid(row=1, column=0, sticky="ew", padx=24, pady=(8, 12))
        metrics_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self._metric_total = MetricCard(
            metrics_frame, title="Total productos", accent_color=COLORS["primary"]
        )
        self._metric_total.grid(row=0, column=0, sticky="ew", padx=(0, 8))

        self._metric_active = MetricCard(
            metrics_frame, title="Productos activos", accent_color=COLORS["success"]
        )
        self._metric_active.grid(row=0, column=1, sticky="ew", padx=4)

        self._metric_low = MetricCard(
            metrics_frame, title="Bajo stock", accent_color=COLORS["warning"]
        )
        self._metric_low.grid(row=0, column=2, sticky="ew", padx=(8, 0))

    def _build_form(self, parent) -> None:
        """Crea el formulario de registro de productos."""
        form_card = ctk.CTkFrame(
            parent,
            fg_color=COLORS["card"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"],
        )
        form_card.grid(row=2, column=0, sticky="ew", padx=24, pady=(0, 12))
        form_card.grid_columnconfigure((0, 1), weight=1)

        self._form_title_label = ctk.CTkLabel(
            form_card,
            text="Registrar producto",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=COLORS["text"],
        )
        self._form_title_label.grid(row=0, column=0, columnspan=2, sticky="w", padx=16, pady=(14, 10))

        # Columna izquierda
        self._entry_code = self._add_form_field(form_card, "Código del producto", 1, 0)
        self._combo_category = self._add_combo_field(form_card, "Categoría", 2, 0)
        self._entry_stock = self._add_form_field(form_card, "Stock actual", 3, 0)
        self._entry_price = self._add_form_field(form_card, "Precio unitario", 4, 0)

        # Columna derecha
        self._entry_name = self._add_form_field(form_card, "Nombre del producto", 1, 1)
        self._entry_provider = self._add_form_field(form_card, "Proveedor", 2, 1)
        self._entry_min_stock = self._add_form_field(form_card, "Stock mínimo", 3, 1)

        active_frame = ctk.CTkFrame(form_card, fg_color="transparent")
        active_frame.grid(row=4, column=1, sticky="w", padx=16, pady=(0, 8))
        ctk.CTkLabel(
            active_frame,
            text="Producto activo",
            font=ctk.CTkFont(size=13),
            text_color=COLORS["muted"],
        ).pack(anchor="w")
        self._check_active = ctk.CTkCheckBox(
            active_frame,
            text="Sí, producto activo",
            font=ctk.CTkFont(size=13),
            text_color=COLORS["text"],
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
        )
        self._check_active.select()
        self._check_active.pack(anchor="w", pady=(4, 0))

        btn_frame = ctk.CTkFrame(form_card, fg_color="transparent")
        btn_frame.grid(row=5, column=0, columnspan=2, sticky="e", padx=16, pady=(8, 14))

        self._btn_save = ctk.CTkButton(
            btn_frame,
            text="Guardar producto",
            width=130,
            height=36,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            command=self._on_save,
        )
        self._btn_save.pack(side="left", padx=(0, 6))

        ctk.CTkButton(
            btn_frame,
            text="Limpiar",
            width=90,
            height=36,
            fg_color=COLORS["surface"],
            hover_color=COLORS["border"],
            border_width=1,
            border_color=COLORS["border"],
            command=self._on_clear,
        ).pack(side="left")

    def _build_search(self, parent) -> None:
        """Crea la sección de búsqueda de productos."""
        search_card = ctk.CTkFrame(
            parent,
            fg_color=COLORS["card"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"],
        )
        search_card.grid(row=3, column=0, sticky="ew", padx=24, pady=(0, 12))
        search_card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            search_card,
            text="Buscar productos",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=COLORS["text"],
        ).grid(row=0, column=0, sticky="w", padx=16, pady=(14, 10))

        actions_frame = ctk.CTkFrame(search_card, fg_color="transparent")
        actions_frame.grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 14))
        actions_frame.grid_columnconfigure(0, weight=1)

        self._entry_search = ctk.CTkEntry(
            actions_frame,
            placeholder_text="Buscar por código, nombre, categoría o proveedor...",
            height=36,
            fg_color=COLORS["surface"],
            border_color=COLORS["border"],
            text_color=COLORS["text"],
        )
        self._entry_search.grid(row=0, column=0, sticky="ew", padx=(0, 8))

        btn_frame = ctk.CTkFrame(actions_frame, fg_color="transparent")
        btn_frame.grid(row=0, column=1, sticky="e")

        ctk.CTkButton(
            btn_frame,
            text="Buscar",
            width=90,
            height=36,
            fg_color=COLORS["success"],
            hover_color="#0D9668",
            command=self._on_search,
        ).pack(side="left", padx=(0, 6))

        ctk.CTkButton(
            btn_frame,
            text="Consultar todos",
            width=120,
            height=36,
            fg_color=COLORS["surface"],
            hover_color=COLORS["border"],
            border_width=1,
            border_color=COLORS["border"],
            command=self._on_load_all,
        ).pack(side="left")

    def _add_form_field(self, parent, label: str, row: int, col: int) -> ctk.CTkEntry:
        """Agrega un label y entry al formulario."""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.grid(row=row, column=col, sticky="ew", padx=16, pady=(0, 8))

        ctk.CTkLabel(
            frame,
            text=label,
            font=ctk.CTkFont(size=13),
            text_color=COLORS["muted"],
        ).pack(anchor="w")

        entry = ctk.CTkEntry(
            frame,
            height=36,
            fg_color=COLORS["surface"],
            border_color=COLORS["border"],
            text_color=COLORS["text"],
        )
        entry.pack(fill="x", pady=(4, 0))
        return entry

    def _add_combo_field(self, parent, label: str, row: int, col: int) -> ctk.CTkComboBox:
        """Agrega un label y combobox al formulario."""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.grid(row=row, column=col, sticky="ew", padx=16, pady=(0, 8))

        ctk.CTkLabel(
            frame,
            text=label,
            font=ctk.CTkFont(size=13),
            text_color=COLORS["muted"],
        ).pack(anchor="w")

        combo = ctk.CTkComboBox(
            frame,
            values=CATEGORIES,
            height=36,
            fg_color=COLORS["surface"],
            border_color=COLORS["border"],
            button_color=COLORS["primary"],
            button_hover_color=COLORS["primary_hover"],
            dropdown_fg_color=COLORS["card"],
            text_color=COLORS["text"],
        )
        combo.set(CATEGORIES[0])
        combo.pack(fill="x", pady=(4, 0))
        return combo

    def _build_table(self, parent) -> None:
        """Crea la tabla de productos con Treeview."""
        table_card = ctk.CTkFrame(
            parent,
            fg_color=COLORS["card"],
            corner_radius=12,
            border_width=1,
            border_color=COLORS["border"],
        )
        table_card.grid(row=4, column=0, sticky="ew", padx=24, pady=(0, 20))
        table_card.grid_columnconfigure(0, weight=1)

        header_frame = ctk.CTkFrame(table_card, fg_color="transparent")
        header_frame.grid(row=0, column=0, sticky="ew", padx=16, pady=(14, 8))
        header_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            header_frame,
            text="Productos registrados",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=COLORS["text"],
        ).grid(row=0, column=0, sticky="w")

        self._btn_edit = ctk.CTkButton(
            header_frame,
            text="Editar",
            width=100,
            height=32,
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["text"],
            text_color_disabled=COLORS["text_disabled_on_accent"],
            state="disabled",
            command=self._on_edit,
        )
        self._btn_edit.grid(row=0, column=1, sticky="e", padx=(0, 8))
        bind_disabled_cursor(self._btn_edit)

        self._btn_delete = ctk.CTkButton(
            header_frame,
            text="Eliminar",
            width=100,
            height=32,
            fg_color=COLORS["danger"],
            hover_color="#DC2626",
            text_color=COLORS["text"],
            text_color_disabled=COLORS["text_disabled_on_accent"],
            state="disabled",
            command=self._on_delete,
        )
        self._btn_delete.grid(row=0, column=2, sticky="e")
        bind_disabled_cursor(self._btn_delete)

        tree_frame = ctk.CTkFrame(table_card, fg_color="transparent", height=260)
        tree_frame.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 12))
        tree_frame.grid_propagate(False)
        tree_frame.grid_columnconfigure(0, weight=1)
        tree_frame.grid_rowconfigure(0, weight=1)

        columns = (
            "id", "code", "name", "category", "provider",
            "stock", "min_stock", "price", "status", "created_at",
        )
        headings = (
            "ID", "Código", "Nombre", "Categoría", "Proveedor",
            "Stock", "Stock mín.", "Precio", "Estado", "Fecha creación",
        )

        self._tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            style="Nova.Treeview",
            selectmode="browse",
        )

        col_widths = [40, 80, 140, 100, 100, 60, 80, 80, 90, 140]
        for col, heading, width in zip(columns, headings, col_widths):
            self._tree.heading(col, text=heading)
            self._tree.column(col, width=width, minwidth=50, anchor="center")

        self._tree.column("name", anchor="w")
        self._tree.column("provider", anchor="w")

        scrollbar = ctk.CTkScrollbar(tree_frame, command=self._tree.yview)
        self._tree.configure(yscrollcommand=scrollbar.set)

        self._tree.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        self._tree.tag_configure("low_stock", foreground=COLORS["warning"])
        self._tree.tag_configure("inactive", foreground=COLORS["muted"])
        self._tree.tag_configure("active", foreground=COLORS["success"])

        self._tree.bind("<<TreeviewSelect>>", self._on_tree_select)

    def _on_tree_select(self, _event=None) -> None:
        """Habilita o deshabilita los botones de acción según la selección."""
        has_selection = self._get_selected_product_id() is not None
        state = "normal" if has_selection else "disabled"
        self._btn_edit.configure(state=state)
        self._btn_delete.configure(state=state)

    def _get_selected_product_id(self) -> int | None:
        """Obtiene el ID del producto seleccionado en la tabla."""
        selection = self._tree.selection()
        if not selection:
            return None
        values = self._tree.item(selection[0], "values")
        if not values:
            return None
        try:
            return int(values[0])
        except (TypeError, ValueError):
            return None

    def _get_selected_product_info(self) -> tuple[int, str, str] | None:
        """Obtiene ID, código y nombre del producto seleccionado."""
        selection = self._tree.selection()
        if not selection:
            return None
        values = self._tree.item(selection[0], "values")
        if not values or len(values) < 3:
            return None
        try:
            return int(values[0]), str(values[1]), str(values[2])
        except (TypeError, ValueError):
            return None

    def _on_edit(self) -> None:
        """Carga el producto seleccionado en el formulario para editarlo."""
        product_id = self._get_selected_product_id()
        if product_id is None:
            messagebox.showerror("Error", "Selecciona un producto para editar.")
            return

        product = self._service.get_product_by_id(product_id)
        if product is None:
            messagebox.showerror("Error", "El producto no existe o ya fue eliminado.")
            return

        self._editing_product_id = product_id
        self._populate_form(product)
        self._form_title_label.configure(text="Editar producto")
        self._btn_save.configure(text="Actualizar producto")

    def _populate_form(self, product: Product) -> None:
        """Rellena el formulario con los datos de un producto."""
        self._entry_code.delete(0, "end")
        self._entry_code.insert(0, product.code)
        self._entry_name.delete(0, "end")
        self._entry_name.insert(0, product.name)
        self._combo_category.set(
            product.category if product.category in CATEGORIES else CATEGORIES[0]
        )
        self._entry_provider.delete(0, "end")
        self._entry_provider.insert(0, product.provider or "")
        self._entry_stock.delete(0, "end")
        self._entry_stock.insert(0, str(product.stock))
        self._entry_min_stock.delete(0, "end")
        self._entry_min_stock.insert(0, str(product.min_stock))
        self._entry_price.delete(0, "end")
        self._entry_price.insert(0, str(product.price))
        if product.is_active:
            self._check_active.select()
        else:
            self._check_active.deselect()

    def _exit_edit_mode(self) -> None:
        """Sale del modo edición y restaura el formulario a creación."""
        self._editing_product_id = None
        self._form_title_label.configure(text="Registrar producto")
        self._btn_save.configure(text="Guardar producto")

    def _on_delete(self) -> None:
        """Elimina el producto seleccionado tras confirmación del usuario."""
        selected = self._get_selected_product_info()
        if selected is None:
            messagebox.showerror("Error", "Selecciona un producto para eliminar.")
            return

        product_id, code, name = selected
        if not messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Eliminar el producto '{code} - {name}'?\n\nEsta acción no se puede deshacer.",
        ):
            return

        success, msg = self._service.delete_product(product_id)
        if success:
            messagebox.showinfo("Éxito", msg)
            self._btn_edit.configure(state="disabled")
            self._btn_delete.configure(state="disabled")
            self._load_products()
        else:
            messagebox.showerror("Error", msg)

    def _on_save(self) -> None:
        """Guarda un producto nuevo o actualiza uno existente."""
        product, parse_error = ProductService.parse_form_data(
            code=self._entry_code.get(),
            name=self._entry_name.get(),
            category=self._combo_category.get(),
            provider=self._entry_provider.get(),
            stock_str=self._entry_stock.get(),
            min_stock_str=self._entry_min_stock.get(),
            price_str=self._entry_price.get(),
            is_active=bool(self._check_active.get()),
        )

        if parse_error:
            messagebox.showerror("Error de validación", parse_error)
            return

        if self._editing_product_id is not None:
            product.id = self._editing_product_id
            success, msg = self._service.update_product(product)
        else:
            success, msg = self._service.register_product(product)

        if success:
            messagebox.showinfo("Éxito", msg)
            self._on_clear()
            self._load_products()
        else:
            messagebox.showerror("Error", msg)

    def _on_clear(self) -> None:
        """Limpia todos los campos del formulario."""
        self._exit_edit_mode()
        self._entry_code.delete(0, "end")
        self._entry_name.delete(0, "end")
        self._combo_category.set(CATEGORIES[0])
        self._entry_provider.delete(0, "end")
        self._entry_stock.delete(0, "end")
        self._entry_min_stock.delete(0, "end")
        self._entry_price.delete(0, "end")
        self._check_active.select()

    def _on_load_all(self) -> None:
        """Carga todos los productos."""
        self._entry_search.delete(0, "end")
        self._load_products()

    def _on_search(self) -> None:
        """Busca productos por término."""
        term = self._entry_search.get()
        products = self._service.search_products(term)
        self._populate_table(products)
        if term.strip() and not products:
            messagebox.showinfo(
                "Sin resultados",
                "No se encontraron productos con ese criterio de búsqueda.",
            )
        self._update_metrics()

    def _load_products(self) -> None:
        """Carga todos los productos y actualiza métricas."""
        products = self._service.get_all_products()
        self._populate_table(products)
        self._update_metrics()

    def _populate_table(self, products: list[Product]) -> None:
        """Llena la tabla con la lista de productos."""
        for item in self._tree.get_children():
            self._tree.delete(item)

        self._btn_edit.configure(state="disabled")
        self._btn_delete.configure(state="disabled")

        for product in products:
            status = ProductService.get_product_status(product)
            if status == "Bajo stock":
                tag = "low_stock"
            elif status == "Inactivo":
                tag = "inactive"
            else:
                tag = "active"

            created = product.created_at[:19].replace("T", " ") if product.created_at else ""

            self._tree.insert(
                "",
                "end",
                values=(
                    product.id,
                    product.code,
                    product.name,
                    product.category,
                    product.provider or "—",
                    product.stock,
                    product.min_stock,
                    f"${product.price:,.2f}",
                    status,
                    created,
                ),
                tags=(tag,),
            )

    def _update_metrics(self) -> None:
        """Actualiza las tarjetas de métricas."""
        metrics = self._service.get_metrics()
        self._metric_total.set_value(str(metrics["total"]))
        self._metric_active.set_value(str(metrics["active"]))
        self._metric_low.set_value(str(metrics["low_stock"]))
