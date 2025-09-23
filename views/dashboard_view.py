import tkinter as tk
from tkinter import ttk

class DashboardApp(tk.Frame):

    def __init__(self, parent, usuario=None, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.usuario = usuario
        self.master.title("Dashboard - Gestión de Aberturas")
        self.master.geometry("1200x700")
        self.configure(bg="#23272e")
        self.pack(fill="both", expand=True)
        self.master.title("Dashboard - Gestión de Aberturas")
        # self.create_widgets()

        # --- Estilos globales ---
        self.option_add("*Font", "Helvetica 10")
        self.option_add("*Background", "#23272e")
        self.option_add("*Foreground", "#fff")
        self.option_add("*Button.Background", "#393e46")
        self.option_add("*Button.Foreground", "#fff")
        self.option_add("*Entry.Background", "#393e46")
        self.option_add("*Entry.Foreground", "#fff")
        self.option_add("*Label.Background", "#23272e")
        self.option_add("*Label.Foreground", "#fff")

        # --- Columnas por módulo ---
        self.module_columns = {
            "Clientes": ["ID", "Nombre", "Email", "Teléfono", "Dirección"],
            "Facturas": ["ID", "Número", "Fecha", "Cliente", "Total"],
            "Materiales": ["ID", "Nombre", "Tipo", "Stock", "Precio"],
            "Presupuestos": ["ID", "Cliente", "Fecha", "Total", "Estado"],
            "Reportes": ["ID", "Tipo", "Fecha", "GeneradoPor"],
            "Usuarios": ["ID", "Usuario", "Rol", "Email", "Estado"],
            "Configuración": ["ID", "Parámetro", "Valor"],
            "Proveedores": ["ID", "Nombre", "Contacto", "Email", "Teléfono"],
            "Productos": ["ID", "Nombre", "Categoría", "Precio", "Stock"],
        }

        self.menu_items = [
            ("Clientes", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Facturas", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Materiales", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Presupuestos", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Reportes", ["Buscar", "Listar"]),
            ("Usuarios", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Configuración", ["Crear", "Actualizar", "Eliminar"]),
            ("Proveedores", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Productos", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
        ]

        self.selected_menu = tk.StringVar(value="Clientes")

        # --- Layout principal ---
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.menu_frame = tk.Frame(self, bg="#23272e", width=220)
        self.menu_frame.grid(row=0, column=0, sticky="nswe")
        self.menu_frame.grid_propagate(False)

        self.content_frame = tk.Frame(self, bg="#23272e")
        self.content_frame.grid(row=0, column=1, sticky="nswe")
        self.content_frame.grid_rowconfigure(1, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)

        # --- Barra superior ---
        self.topbar_frame = tk.Frame(self.content_frame, bg="#23272e")
        self.topbar_frame.grid(row=0, column=0, sticky="ew", padx=12, pady=(12, 6))
        self.topbar_frame.grid_columnconfigure(1, weight=1)

        self.search_label = tk.Label(
            self.topbar_frame,
            text=f"Buscar en {self.selected_menu.get()}",
            font=("Helvetica", 13, "bold"),
            fg="#00adb5",
        )
        self.search_label.grid(row=0, column=0, sticky="w")

        # --- Tabla principal ---
        self.table_frame = tk.Frame(self.content_frame, bg="#23272e")
        self.table_frame.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 12))
        self.table_frame.grid_rowconfigure(0, weight=1)
        self.table_frame.grid_columnconfigure(0, weight=1)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#23272e",
            foreground="#fff",
            fieldbackground="#23272e",
            rowheight=26,
            font=("Helvetica", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#393e46",
            foreground="#00adb5",
            font=("Helvetica", 10, "bold"),
        )

        self.tree = ttk.Treeview(
            self.table_frame, columns=(), show="headings", selectmode="browse"
        )
        self.tree.grid(row=0, column=0, sticky="nsew")

        self.v_scroll = ttk.Scrollbar(
            self.table_frame, orient="vertical", command=self.tree.yview
        )
        self.v_scroll.grid(row=0, column=1, sticky="ns")
        self.h_scroll = ttk.Scrollbar(
            self.table_frame, orient="horizontal", command=self.tree.xview
        )
        self.h_scroll.grid(row=1, column=0, sticky="ew")
        self.tree.configure(
            yscrollcommand=self.v_scroll.set, xscrollcommand=self.h_scroll.set
        )

        # --- Área inferior ---
        self.action_frame = tk.Frame(self.content_frame, bg="#23272e")
        self.action_frame.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 12))
        self.action_frame.grid_columnconfigure(0, weight=1)

        self.crud_buttons = []
        self.summary_label = tk.Label(
            self.action_frame, text="", font=("Helvetica", 10, "italic"), fg="#aaa"
        )
        self.summary_label.grid(row=0, column=1, sticky="e", padx=(8, 0))

        # --- Menú lateral con submenús ---
        self.submenu_frames = {}
        for menu, actions in self.menu_items:
            btn = tk.Button(
                self.menu_frame,
                text=menu,
                font=("Helvetica", 11, "bold"),
                bg="#393e46",
                fg="#fff",
                anchor="w",
                command=lambda m=menu: self.toggle_submenu(m),
            )
            btn.pack(fill="x", pady=(2, 0), padx=8)
            submenu = tk.Frame(self.menu_frame, bg="#23272e")
            for action in actions:
                sub_btn = tk.Button(
                    submenu,
                    text=action,
                    font=("Helvetica", 10),
                    bg="#23272e",
                    fg="#fff",
                    anchor="w",
                    command=lambda a=action, m=menu: self.on_submenu_click(m, a),
                )
                sub_btn.pack(fill="x", padx=24, pady=1)
            self.submenu_frames[menu] = submenu

        self.open_submenu("Clientes")
        self.update_table_columns("Clientes")
        self.update_action_buttons("Clientes")

    def toggle_submenu(self, menu):
        for m, frame in self.submenu_frames.items():
            frame.pack_forget()
        self.open_submenu(menu)

    def open_submenu(self, menu):
        self.selected_menu.set(menu)
        submenu = self.submenu_frames[menu]
        submenu.pack(fill="x", padx=0, pady=(0, 4))

    def on_submenu_click(self, menu, action):
        self.selected_menu.set(menu)
        self.update_table_columns(menu)
        self.update_search_label()
        self.update_action_buttons(menu)
        print(f"{action} en {menu}")

    def update_table_columns(self, module):
        columns = self.module_columns.get(module, [])
        self.tree.config(columns=columns)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, anchor="center")
        self.load_table_data(module)

    def update_search_label(self):
        self.search_label.config(text=f"Buscar en {self.selected_menu.get()}")

    def update_action_buttons(self, module):
        for btn in self.crud_buttons:
            btn.destroy()
        self.crud_buttons.clear()
        actions = next((acts for m, acts in self.menu_items if m == module), [])
        for idx, action in enumerate(actions):
            btn = tk.Button(
                self.action_frame,
                text=action,
                font=("Helvetica", 10, "bold"),
                bg="#00adb5",
                fg="#fff",
                relief="flat",
                padx=12,
                pady=4,
                command=lambda a=action, m=module: self.on_submenu_click(m, a),
            )
            btn.grid(row=0, column=idx, padx=(0, 6), sticky="w")
            self.crud_buttons.append(btn)
        self.update_summary_label(module)

    def update_summary_label(self, module):
        count = len(self.tree.get_children())
        self.summary_label.config(text=f"{count} registros en {module}")

    def load_table_data(self, module):
        for row in self.tree.get_children():
            self.tree.delete(row)

        data = []

    def load_table_data(self, module):
        for row in self.tree.get_children():
            self.tree.delete(row)

        data = []
        try:
            if module == "Clientes":
                from controllers.clientes_controller import obtener_clientes

                data = obtener_clientes()
            elif module == "Facturas":
                from controllers.facturas_controller import obtener_facturas

                data = obtener_facturas()
            elif module == "Materiales":
                from controllers.materiales_controller import obtener_materiales

                data = obtener_materiales()
            elif module == "Presupuestos":
                from controllers.presupuestos_controller import obtener_presupuestos

                data = obtener_presupuestos()
            elif module == "Usuarios":
                from controllers.usuarios_controller import obtener_usuarios

                data = obtener_usuarios()
            elif module == "Proveedores":
                from controllers.proveedores_controller import obtener_proveedores

                data = obtener_proveedores()
            elif module == "Productos":
                from controllers.productos_controller import obtener_productos

                data = obtener_productos()
            """elif module == "Configuración":
                from controllers.configuracion_controller import obtener_configuracion
                data = obtener_configuracion()
            elif module == "Reportes":
                from controllers.reportes_controller import obtener_reportes
                data = obtener_reportes()"""
        except Exception as e:
            print(f"Error al cargar datos de {module}: {e}")
            data = []

        # Insertar datos en la tabla
        for item in data:
            if isinstance(item, dict):
                values = [
                    item.get(col, "") for col in self.module_columns.get(module, [])
                ]
            else:
                values = list(item)
            self.tree.insert("", "end", values=values)

        self.update_summary_label(module)


Dashboard = DashboardApp

if __name__ == "__main__":
    app = DashboardApp()
    app.mainloop()
