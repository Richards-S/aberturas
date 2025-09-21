import tkinter as tk
from tkinter import ttk

class DashboardApp(tk.Tk):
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

if __name__ == "__main__":
	app = DashboardApp()
	app.mainloop()
