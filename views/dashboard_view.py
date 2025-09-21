
import tkinter as tk
from tkinter import ttk

class Dashboard(tk.Frame):
	def __init__(self, parent, *args, **kwargs):
		super().__init__(parent, *args, **kwargs)
		# --- MAIN CONTENT AREA ---
		self.content_frame = tk.Frame(self, bg="#23272e")
		self.content_frame.pack(side="left", fill="both", expand=True)

		# --- TOP SEARCH BAR WITH DYNAMIC LABEL AND SUGGESTIONS ---
		self.selected_menu = tk.StringVar(value="Clientes")
		self.search_bar = tk.Frame(self.content_frame, bg="#23272e")
		self.search_bar.pack(fill="x", padx=20, pady=(20, 10))
		self.search_label = tk.Label(self.search_bar, text="Buscar en Clientes", font=("Helvetica", 12, "bold"), fg="#fff", bg="#23272e")
		self.search_label.pack(side="left", padx=(0, 10))
		self.search_var = tk.StringVar()
		self.search_entry = tk.Entry(self.search_bar, textvariable=self.search_var, font=("Helvetica", 11), width=30, bg="#393e46", fg="#fff", insertbackground="#fff")
		self.search_entry.pack(side="left", padx=(0, 10))
		self.search_entry.bind('<KeyRelease>', self.update_suggestions)
		self.suggestion_box = tk.Listbox(self.search_bar, font=("Helvetica", 10), width=30, height=0, bg="#23272e", fg="#b0b3b8", selectbackground="#393e46", activestyle='none', borderwidth=0, highlightthickness=0)
		self.suggestion_box.pack(side="left", padx=(0, 10))
		self.suggestion_box.bind('<<ListboxSelect>>', self.select_suggestion)
		self.suggestions = []

		# --- MAIN DYNAMIC TABLE WITH SCROLLBARS ---
		self.table_frame = tk.Frame(self.content_frame, bg="#23272e")
		self.table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 10))
		self.table_columns = ["ID", "Name", "Price"]
		self.table = ttk.Treeview(self.table_frame, columns=self.table_columns, show="headings", selectmode="browse")
		for col in self.table_columns:
			self.table.heading(col, text=col)
			self.table.column(col, width=120, anchor="center")
		self.table.grid(row=0, column=0, sticky="nsew")
		self.table_vsb = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.table.yview)
		self.table_hsb = ttk.Scrollbar(self.table_frame, orient="horizontal", command=self.table.xview)
		self.table.configure(yscrollcommand=self.table_vsb.set, xscrollcommand=self.table_hsb.set)
		self.table_vsb.grid(row=0, column=1, sticky="ns")
		self.table_hsb.grid(row=1, column=0, sticky="ew")
		self.table_frame.grid_rowconfigure(0, weight=1)
		self.table_frame.grid_columnconfigure(0, weight=1)
		self.table.bind("<Button-3>", self.show_table_context_menu)
		self.table.bind("<<TreeviewSelect>>", self.on_table_select)

		# Context menu for table rows
		self.table_menu = tk.Menu(self, tearoff=0, bg="#393e46", fg="#fff")
		self.table_menu.add_command(label="Editar", command=self.edit_row)
		self.table_menu.add_command(label="Quitar", command=self.remove_row)

		# --- PRICE SUMMARY LABEL ---
		self.price_summary_label = tk.Label(self.content_frame, text="Total: $0.00", font=("Helvetica", 12, "bold"), fg="#44d362", bg="#23272e", anchor="w")
		self.price_summary_label.pack(fill="x", padx=20, pady=(0, 10))
		self.update_price_summary()

		# --- SECONDARY DETAIL TABLE (placeholder) ---
		self.detail_table_frame = tk.Frame(self.content_frame, bg="#23272e")
		self.detail_table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 10))
		self.detail_table_columns = ["DetalleID", "Descripción", "Cantidad", "Precio"]
		self.detail_table = ttk.Treeview(self.detail_table_frame, columns=self.detail_table_columns, show="headings", selectmode="browse")
		for col in self.detail_table_columns:
			self.detail_table.heading(col, text=col)
			self.detail_table.column(col, width=100, anchor="center")
		self.detail_table.grid(row=0, column=0, sticky="nsew")
		self.detail_table_vsb = ttk.Scrollbar(self.detail_table_frame, orient="vertical", command=self.detail_table.yview)
		self.detail_table_hsb = ttk.Scrollbar(self.detail_table_frame, orient="horizontal", command=self.detail_table.xview)
		self.detail_table.configure(yscrollcommand=self.detail_table_vsb.set, xscrollcommand=self.detail_table_hsb.set)
		self.detail_table_vsb.grid(row=0, column=1, sticky="ns")
		self.detail_table_hsb.grid(row=1, column=0, sticky="ew")
		self.detail_table_frame.grid_rowconfigure(0, weight=1)
		self.detail_table_frame.grid_columnconfigure(0, weight=1)

		# --- ACTION BUTTONS ---
		self.action_buttons_frame = tk.Frame(self.content_frame, bg="#23272e")
		self.action_buttons_frame.pack(fill="x", padx=20, pady=(0, 20))
		self.btn_new_budget = tk.Button(self.action_buttons_frame, text="Nuevo Presupuesto", font=("Helvetica", 11), bg="#393e46", fg="#fff", command=self.nuevo_presupuesto)
		self.btn_preview = tk.Button(self.action_buttons_frame, text="Previsualizar", font=("Helvetica", 11), bg="#393e46", fg="#fff", command=self.previsualizar)
		self.btn_save = tk.Button(self.action_buttons_frame, text="Guardar", font=("Helvetica", 11), bg="#393e46", fg="#fff", command=self.guardar)
		self.btn_print = tk.Button(self.action_buttons_frame, text="Imprimir", font=("Helvetica", 11), bg="#393e46", fg="#fff", command=self.imprimir)
		self.btn_export = tk.Button(self.action_buttons_frame, text="Exportar", font=("Helvetica", 11), bg="#393e46", fg="#fff", command=self.exportar)
		self.btn_new_budget.pack(side="left", padx=(0, 10))
		self.btn_preview.pack(side="left", padx=(0, 10))
		self.btn_save.pack(side="left", padx=(0, 10))
		self.btn_print.pack(side="left", padx=(0, 10))
		self.btn_export.pack(side="left", padx=(0, 10))

	def update_price_summary(self):
		total = 0.0
		for row in self.table.get_children():
			values = self.table.item(row, 'values')
			if len(values) >= 3:
				try:
					total += float(values[2])
				except Exception:
					pass
		color = "#44d362" if total < 1000 else ("#ffd700" if total < 5000 else "#ff5555")
		self.price_summary_label.config(text=f"Total: ${total:,.2f}", fg=color)

	def nuevo_presupuesto(self):
		print("Nuevo Presupuesto")

	def previsualizar(self):
		print("Previsualizar")

	def guardar(self):
		print("Guardar")

	def imprimir(self):
		print("Imprimir")

	def exportar(self):
		print("Exportar")

	def set_menu_selection(self, menu_name):
		self.selected_menu.set(menu_name)
		self.search_label.config(text=f"Buscar en {menu_name}")
		self.search_var.set("")
		self.suggestion_box.delete(0, tk.END)
		# Actualizar columnas de la tabla principal dinámicamente
		columns = {"Clientes": ["ID", "Name", "Price"], "Facturas": ["ID", "Factura", "Price"], "Materiales": ["ID", "Material", "Price"]}
		self.table_columns = columns.get(menu_name, ["ID", "Name", "Price"])
		self.table.config(columns=self.table_columns)
		for col in self.table_columns:
			self.table.heading(col, text=col)
			self.table.column(col, width=120, anchor="center")
		for row in self.table.get_children():
			self.table.delete(row)
		self.update_price_summary()

	def update_suggestions(self, event=None):
		query = self.search_var.get().lower()
		module = self.selected_menu.get()
		all_data = {
			"Clientes": ["Juan Perez", "Maria Lopez", "Carlos Gomez", "Ana Torres", "Pedro Ruiz", "Lucia Diaz"],
			"Facturas": ["F-001", "F-002", "F-003", "F-004", "F-005"],
			"Materiales": ["Aluminio", "Vidrio", "Tornillo", "Bisagra", "Burlete"],
			"Presupuestos": ["P-1001", "P-1002", "P-1003"],
			"Reportes": ["Ventas", "Stock", "Clientes"],
			"Usuarios": ["admin", "user1", "user2"],
			"Configuración": ["General", "Seguridad", "Notificaciones"],
			"Proveedores": ["Proveedor A", "Proveedor B", "Proveedor C"],
			"Productos": ["Puerta", "Ventana", "Mosquitero"],
		}
		data = all_data.get(module, [])
		filtered = [item for item in data if query in item.lower()][:5]
		self.suggestion_box.delete(0, tk.END)
		for item in filtered:
			self.suggestion_box.insert(tk.END, item)
		self.suggestions = filtered
		self.suggestion_box.config(height=len(filtered))
		self.update_price_summary()

	def select_suggestion(self, event=None):
		if not self.suggestion_box.curselection():
			return
		idx = self.suggestion_box.curselection()[0]
		value = self.suggestions[idx]
		self.search_var.set(value)
		self.suggestion_box.delete(0, tk.END)
		self.update_price_summary()

	def show_table_context_menu(self, event):
		row_id = self.table.identify_row(event.y)
		if row_id:
			self.table.selection_set(row_id)
			self.table_menu.tk_popup(event.x_root, event.y_root)

	def edit_row(self):
		# Aquí iría la lógica para editar una fila
		print("Editar fila")
		self.update_price_summary()

	def remove_row(self):
		# Aquí iría la lógica para eliminar una fila seleccionada
		selected = self.table.selection()
		for row in selected:
			self.table.delete(row)
		print("Fila eliminada")
		self.update_price_summary()

	def on_table_select(self, event=None):
		# Placeholder for row selection logic
		pass
