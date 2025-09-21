import tkinter as tk
from tkinter import ttk

class DashboardApp(tk.Tk):
	def load_table_data(self, module):
		# Limpiar filas actuales
		for row in self.tree.get_children():
			self.tree.delete(row)
		# Obtener datos según el módulo (ejemplo: se debe conectar con los controladores reales)
		data = []
		if module == "Clientes":
			try:
				from controllers.clientes_controller import obtener_clientes
				data = obtener_clientes()
			except Exception:
				data = []
		elif module == "Facturas":
			try:
				from controllers.facturas_controller import obtener_facturas
				data = obtener_facturas()
			except Exception:
				data = []
		elif module == "Materiales":
			try:
				from controllers.materiales_controller import obtener_materiales
				data = obtener_materiales()
			except Exception:
				data = []
		elif module == "Presupuestos":
			try:
				from controllers.presupuestos_controller import obtener_presupuestos
				data = obtener_presupuestos()
			except Exception:
				data = []
		elif module == "Usuarios":
			try:
				from controllers.usuarios_controller import obtener_usuarios
				data = obtener_usuarios()
			except Exception:
				data = []
		elif module == "Proveedores":
			try:
				from controllers.proveedores_controller import obtener_proveedores
				data = obtener_proveedores()
			except Exception:
				data = []
		elif module == "Productos":
			try:
				from controllers.productos_controller import obtener_productos
				data = obtener_productos()
			except Exception:
				data = []
		# Para módulos sin datos, dejar vacío
		# Insertar datos en la tabla
		for item in data:
			if isinstance(item, dict):
				values = [item.get(col, "") for col in self.module_columns.get(module, [])]
			else:
				values = list(item)
			self.tree.insert("", "end", values=values)
		# Actualizar resumen
		self.update_summary_label(module)
	def __init__(self):
		super().__init__()
		self.title("Dashboard - Gestión de Aberturas")
		self.geometry("1200x700")
		self.configure(bg="#23272e")
		self.option_add("*Font", "Helvetica 10")
		self.option_add("*Background", "#23272e")
		self.option_add("*Foreground", "#fff")
		self.option_add("*Button.Background", "#393e46")
		self.option_add("*Button.Foreground", "#fff")
		self.option_add("*Entry.Background", "#393e46")
		self.option_add("*Entry.Foreground", "#fff")
		self.option_add("*Label.Background", "#23272e")
		self.option_add("*Label.Foreground", "#fff")

		# Layout principal responsive
		self.grid_rowconfigure(0, weight=1)
		self.grid_columnconfigure(1, weight=1)

		# Frame lateral izquierdo (menú)
		self.menu_frame = tk.Frame(self, bg="#23272e", width=220)
		self.menu_frame.grid(row=0, column=0, sticky="nswe")
		self.menu_frame.grid_propagate(False)

		# Frame central (contenido dinámico)
		self.content_frame = tk.Frame(self, bg="#23272e")
		self.content_frame.grid(row=0, column=1, sticky="nswe")
		self.content_frame.grid_rowconfigure(0, weight=1)
		self.content_frame.grid_columnconfigure(0, weight=1)

		# --- Barra superior con etiqueta de búsqueda ---
		self.topbar_frame = tk.Frame(self.content_frame, bg="#23272e")
		self.topbar_frame.grid(row=0, column=0, sticky="ew", padx=12, pady=(12, 6))
		self.topbar_frame.grid_columnconfigure(1, weight=1)

		self.search_label = tk.Label(
			self.topbar_frame,
			text=f"Buscar en {self.selected_menu.get()}",
			font=("Helvetica", 13, "bold"),
			bg="#23272e",
			fg="#00adb5"
		)
		self.search_label.grid(row=0, column=0, sticky="w")

		# Placeholder para barra de búsqueda (Entry) si se requiere en el futuro
		# self.search_entry = tk.Entry(self.topbar_frame, width=30)
		# self.search_entry.grid(row=0, column=1, sticky="w", padx=(16,0))

		# --- Área para la tabla dinámica (se agregará en el siguiente paso) ---
		self.table_frame = tk.Frame(self.content_frame, bg="#23272e")
		self.table_frame.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 12))
		self.table_frame.grid_rowconfigure(0, weight=1)
		self.table_frame.grid_columnconfigure(0, weight=1)

		# --- Área inferior para acciones y resumen ---
		self.action_frame = tk.Frame(self.content_frame, bg="#23272e")
		self.action_frame.grid(row=2, column=0, sticky="ew", padx=12, pady=(0, 12))
		self.action_frame.grid_columnconfigure(0, weight=1)

		# Botones CRUD dinámicos
		self.crud_buttons = []
		self.update_action_buttons(self.selected_menu.get())

		# Etiqueta de resumen
		self.summary_label = tk.Label(self.action_frame, text="", font=("Helvetica", 10, "italic"), bg="#23272e", fg="#aaa")
		self.summary_label.grid(row=0, column=1, sticky="e", padx=(8,0))

	def update_action_buttons(self, module):
		# Eliminar botones anteriores
		for btn in self.crud_buttons:
			btn.destroy()
		self.crud_buttons.clear()
		# Determinar acciones según el módulo
		actions = []
		for m, acts in self.menu_items:
			if m == module:
				actions = acts
				break
		# Crear botones
		for idx, action in enumerate(actions):
			btn = tk.Button(self.action_frame, text=action, font=("Helvetica", 10, "bold"), bg="#00adb5", fg="#fff", relief="flat", padx=12, pady=4,
							command=lambda a=action, m=module: self.on_submenu_click(m, a))
			btn.grid(row=0, column=idx, padx=(0, 6), sticky="w")
			self.crud_buttons.append(btn)
		# Actualizar resumen
		self.update_summary_label(module)

	def update_summary_label(self, module):
		# Placeholder: mostrar cantidad de filas (se puede mejorar con datos reales)
		count = len(self.tree.get_children())
		self.summary_label.config(text=f"{count} registros en {module}")
		# --- Menú lateral izquierdo con submenús ---
		self.menu_items = [
			("Clientes",    ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
			("Facturas",    ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
			("Materiales",  ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
			("Presupuestos",["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
			("Reportes",    ["Buscar", "Listar"]),
			("Usuarios",    ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
			("Configuración",["Crear", "Actualizar", "Eliminar"]),
			("Proveedores", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
			("Productos",   ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
		]
		self.selected_menu = tk.StringVar(value="Clientes")
		self.submenu_frames = {}
		for idx, (menu, actions) in enumerate(self.menu_items):
			btn = tk.Button(self.menu_frame, text=menu, font=("Helvetica", 11, "bold"), bg="#393e46", fg="#fff", relief="flat", anchor="w", command=lambda m=menu: self.toggle_submenu(m))
			btn.pack(fill="x", pady=(2,0), padx=8)
			submenu = tk.Frame(self.menu_frame, bg="#23272e")
			for action in actions:
				sub_btn = tk.Button(submenu, text=action, font=("Helvetica", 10), bg="#23272e", fg="#fff", relief="flat", anchor="w", command=lambda a=action, m=menu: self.on_submenu_click(m, a))
				sub_btn.pack(fill="x", padx=24, pady=1)
			self.submenu_frames[menu] = submenu
		self.open_submenu("Clientes")

	def toggle_submenu(self, menu):
		# Oculta todos los submenús y muestra solo el seleccionado
		for m, frame in self.submenu_frames.items():
			frame.pack_forget()
		self.open_submenu(menu)

	def open_submenu(self, menu):
		self.selected_menu.set(menu)
		submenu = self.submenu_frames[menu]
		submenu.pack(fill="x", padx=0, pady=(0, 4))

	def on_submenu_click(self, menu, action):
		# Aquí se puede conectar la lógica de cada acción CRUD
		print(f"{action} en {menu}")
		self.grid_columnconfigure(1, weight=1)

		# Frame lateral izquierdo (menú)
		self.menu_frame = tk.Frame(self, bg="#23272e", width=220)
		self.menu_frame.grid(row=0, column=0, sticky="nswe")
		self.menu_frame.grid_propagate(False)

		# Frame central (contenido dinámico)
		self.content_frame = tk.Frame(self, bg="#23272e")
		self.content_frame.grid(row=0, column=1, sticky="nswe")
		self.content_frame.grid_rowconfigure(0, weight=1)
		self.content_frame.grid_columnconfigure(0, weight=1)


		# --- Tabla principal (Treeview) con scrolls ---
		style = ttk.Style()
		style.theme_use("clam")
		style.configure("Treeview",
				background="#23272e",
				foreground="#fff",
				fieldbackground="#23272e",
				rowheight=26,
				font=("Helvetica", 10))
		style.configure("Treeview.Heading",
				background="#393e46",
				foreground="#00adb5",
				font=("Helvetica", 10, "bold"))

		self.tree = ttk.Treeview(self.table_frame, columns=(), show="headings", selectmode="browse")
		self.tree.grid(row=0, column=0, sticky="nsew")

		self.v_scroll = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
		self.v_scroll.grid(row=0, column=1, sticky="ns")
		self.h_scroll = ttk.Scrollbar(self.table_frame, orient="horizontal", command=self.tree.xview)
		self.h_scroll.grid(row=1, column=0, sticky="ew")
		self.tree.configure(yscrollcommand=self.v_scroll.set, xscrollcommand=self.h_scroll.set)

		# Inicializar tabla y etiqueta según módulo seleccionado
		self.update_table_columns(self.selected_menu.get())
		self.update_search_label()

		def update_table_columns(self, module):
			columns = self.module_columns.get(module, [])
			self.tree.config(columns=columns)
			for col in self.tree["columns"]:
				self.tree.heading(col, text=col)
				self.tree.column(col, width=120, anchor="center")
			self.load_table_data(module)

		def update_search_label(self):
			self.search_label.config(text=f"Buscar en {self.selected_menu.get()}")

		def on_submenu_click(self, menu, action):
			# Actualizar tabla, etiqueta y botones al cambiar de módulo
			self.selected_menu.set(menu)
			self.update_table_columns(menu)
			self.update_search_label()
			self.update_action_buttons(menu)
			# Aquí se puede conectar la lógica de cada acción CRUD
			print(f"{action} en {menu}")

if __name__ == "__main__":
	app = DashboardApp()
	app.mainloop()
