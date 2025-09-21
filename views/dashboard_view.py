import tkinter as tk
from tkinter import ttk, messagebox
from controllers.clientes_controller import listar_clientes
from controllers.materiales_controller import listar_materiales
from controllers.presupuestos_controller import crear_presupuesto, listar_presupuestos
from controllers.detalle_presupuesto_controller import agregar_detalle, listar_detalles_por_presupuesto
from models.presupuestos import Presupuesto
from models.detalle_presupuesto import DetallePresupuesto
import datetime

class Dashboard(tk.Frame):

	def __init__(self, master=None, usuario=None, **kwargs):
		super().__init__(master, **kwargs)
		self.usuario = usuario
		self.pack(fill="both", expand=True)
		self.configure(bg="#222831")
		# ...existing code for main_frame, left_menu, etc...
		# Frame central
		self.center_frame = tk.Frame(self.main_frame, bg="#393e46")
		self.center_frame.pack(side="left", fill="both", expand=True)
		# --- CONTENEDOR DINÁMICO PARA MENÚ CRUD ---
		self.menu_crud_frame = tk.Frame(self.center_frame, bg="#393e46")
		self.menu_crud_frame.pack(fill="x", padx=10, pady=(0, 5))
		# ...resto de la inicialización...


	def mostrar_menu_crud(self, modelo):
		# Limpia el frame dinámico
		for widget in self.menu_crud_frame.winfo_children():
			widget.destroy()
		# Diccionario de campos por modelo (basado en la base de datos)
		campos = {
			"Usuarios": ["Nombre", "Apellido", "Email", "Telefono", "Rol", "Estado", "Password"],
			"Clientes": ["Nombre", "CUIT_DNI", "Estado", "FechaAlta"],
			"Proveedores": ["Nombre", "Telefono", "Email", "Estado"],
			"Materiales": ["CodigoMaterial", "Nombre", "ProveedorID", "Precio", "Estado"],
			"Productos": ["Nombre", "Alto", "Ancho", "Precio", "Estado"],
			"Presupuestos": ["ClienteID", "Estado", "TotalEstimado", "FechaCreacion"],
			"Ventas": ["PresupuestoID", "Fecha", "Total"],
			"Facturas": ["VentaID", "EstadoPago", "MontoTotal", "FechaEmision"],
			"Auditoria": ["UsuarioID", "Accion", "Descripcion", "FechaHora"],
		}
		# Botones CRUD
		acciones = [
			("Crear", lambda: self.accion_crud(modelo, "crear")),
			("Buscar", lambda: self.accion_crud(modelo, "buscar")),
			("Actualizar", lambda: self.accion_crud(modelo, "actualizar")),
			("Eliminar", lambda: self.accion_crud(modelo, "eliminar")),
			("Listar", lambda: self.accion_crud(modelo, "listar")),
		]
		# Renderiza botones uno al lado del otro
		for texto, comando in acciones:
			btn = tk.Button(self.menu_crud_frame, text=f"{texto} {modelo}", command=comando, font=("Helvetica", 10, "bold"), bg="#2196F3", fg="#fff")
			btn.pack(side="left", padx=4)
		# Renderiza campos de entrada debajo de los botones
		campos_frame = tk.Frame(self.menu_crud_frame, bg="#393e46")
		campos_frame.pack(fill="x", pady=(8, 0))
		for campo in campos.get(modelo, []):
			tk.Label(campos_frame, text=f"{campo}:", font=("Helvetica", 10), fg="#fff", bg="#393e46").pack(side="left", padx=(0, 4))
			tk.Entry(campos_frame, font=("Helvetica", 10), width=12).pack(side="left", padx=(0, 8))

	def accion_crud(self, modelo, accion):
		# Placeholder para acciones CRUD
		messagebox.showinfo(f"{accion.title()} {modelo}", f"Acción '{accion}' para {modelo}")

	# Solo una versión de mostrar_menu_crud y accion_crud
	def mostrar_menu_crud(self, modelo):
		# Limpia el frame dinámico
		for widget in self.menu_crud_frame.winfo_children():
			widget.destroy()
		# Diccionario de campos por modelo (basado en la base de datos)
		campos = {
			"Usuarios": ["Nombre", "Apellido", "Email", "Telefono", "Rol", "Estado", "Password"],
			"Clientes": ["Nombre", "CUIT_DNI", "Estado", "FechaAlta"],
			"Proveedores": ["Nombre", "Telefono", "Email", "Estado"],
			"Materiales": ["CodigoMaterial", "Nombre", "ProveedorID", "Precio", "Estado"],
			"Productos": ["Nombre", "Alto", "Ancho", "Precio", "Estado"],
			"Presupuestos": ["ClienteID", "Estado", "TotalEstimado", "FechaCreacion"],
			"Ventas": ["PresupuestoID", "Fecha", "Total"],
			"Facturas": ["VentaID", "EstadoPago", "MontoTotal", "FechaEmision"],
			"Auditoria": ["UsuarioID", "Accion", "Descripcion", "FechaHora"],
		}
		# Botones CRUD
		acciones = [
			("Crear", lambda: self.accion_crud(modelo, "crear")),
			("Buscar", lambda: self.accion_crud(modelo, "buscar")),
			("Actualizar", lambda: self.accion_crud(modelo, "actualizar")),
			("Eliminar", lambda: self.accion_crud(modelo, "eliminar")),
			("Listar", lambda: self.accion_crud(modelo, "listar")),
		]
		# Renderiza botones uno al lado del otro
		for texto, comando in acciones:
			btn = tk.Button(self.menu_crud_frame, text=f"{texto} {modelo}", command=comando, font=("Helvetica", 10, "bold"), bg="#2196F3", fg="#fff")
			btn.pack(side="left", padx=4)
		# Renderiza campos de entrada debajo de los botones
		campos_frame = tk.Frame(self.menu_crud_frame, bg="#393e46")
		campos_frame.pack(fill="x", pady=(8, 0))
		for campo in campos.get(modelo, []):
			tk.Label(campos_frame, text=f"{campo}:", font=("Helvetica", 10), fg="#fff", bg="#393e46").pack(side="left", padx=(0, 4))
			tk.Entry(campos_frame, font=("Helvetica", 10), width=12).pack(side="left", padx=(0, 8))

	def accion_crud(self, modelo, accion):
		# Placeholder para acciones CRUD
		messagebox.showinfo(f"{accion.title()} {modelo}", f"Acción '{accion}' para {modelo}")
	def __init__(self, master=None, usuario=None, **kwargs):
		super().__init__(master, **kwargs)
		self.usuario = usuario
		self.pack(fill="both", expand=True)
		self.configure(bg="#222831")

		# Frame principal responsive
		self.main_frame = tk.Frame(self, bg="#222831")
		self.main_frame.pack(fill="both", expand=True)

		# Menú lateral izquierdo responsive con estilos oscuros
		self.left_menu = tk.Frame(self.main_frame, width=180, bg="#222831")
		self.left_menu.pack(side="left", fill="y")
		self.left_menu.pack_propagate(False)
		tk.Label(self.left_menu, text="MENÚ", bg="#393e46", fg="#fff", font=("Helvetica", 13, "bold")).pack(pady=(10, 8), fill="x")
		menu_items = [
			("Usuarios", lambda: self.mostrar_menu_crud("Usuarios")),
			("Clientes", lambda: self.mostrar_menu_crud("Clientes")),
			("Proveedores", lambda: self.mostrar_menu_crud("Proveedores")),
			("Presupuestos", lambda: self.mostrar_menu_crud("Presupuestos")),
			("Materiales", lambda: self.mostrar_menu_crud("Materiales")),
			("Productos", lambda: self.mostrar_menu_crud("Productos")),
			("Ventas", lambda: self.mostrar_menu_crud("Ventas")),
			("Facturas", lambda: self.mostrar_menu_crud("Facturas")),
			("Auditoria", lambda: self.mostrar_menu_crud("Auditoria")),
			("Cerrar sesión", self.cerrar_sesion)
		]
		self.menu_btns = []
		for texto, comando in menu_items:
			btn = tk.Button(self.left_menu, text=texto, command=comando, font=("Helvetica", 11, "bold"), bg="#00adb5", fg="#fff", activebackground="#393e46", activeforeground="#fff", relief="flat", cursor="hand2")
			btn.pack(pady=4, fill="x", padx=10)
			self.menu_btns.append(btn)

        # Diccionario de columnas para cada tipo de búsqueda
		self.tabla_columnas = {
			"usuarios": (["UsuarioID", "Nombre", "Rol", "Email", "Estado"], [80, 140, 80, 180, 80]),
			"clientes": (["ClienteID", "Nombre", "CUIT_DNI", "Direccion", "Telefono", "Email", "FechaAlta", "Estado"], [80, 140, 100, 140, 100, 180, 100, 80]),
			"proveedores": (["ProveedorID", "Nombre", "Contacto", "Telefono", "Email", "Estado"], [80, 140, 120, 100, 180, 80]),
			"presupuestos": (["PresupuestoID", "ClienteID", "UsuarioID", "FechaCreacion", "FechaVencimiento", "Estado", "TotalEstimado", "Observaciones"], [80, 80, 80, 100, 100, 80, 100, 120]),
			"materiales": (["CodigoMaterial", "Nombre", "Descripcion", "UnidadMedida", "StockActual", "PrecioActual"], [90, 160, 180, 70, 70, 90]),
			"productos": (["ProductoID", "Nombre", "Tipo", "Precio", "Stock", "Estado"], [80, 140, 100, 90, 70, 80]),
			"facturas": (["FacturaID", "ClienteID", "Fecha", "Total", "Estado"], [80, 80, 100, 100, 80]),
			"reportes": (["ReporteID", "Tipo", "Fecha", "Usuario", "Estado"], [80, 100, 100, 100, 80])
		}

		# Frame central
		self.center_frame = tk.Frame(self.main_frame, bg="#393e46")
		self.center_frame.pack(side="left", fill="both", expand=True)

		# Campo de búsqueda con criterios
		search_frame = tk.Frame(self.center_frame, bg="#393e46")
		search_frame.pack(fill="x", padx=10, pady=(10, 0))
		tk.Label(search_frame, text="Buscar:", font=("Helvetica", 12), fg="#fff", bg="#393e46").pack(side="left")
		self.combo_criterio = ttk.Combobox(search_frame, values=[
			"Material", "Código", "Nombre", "Descripción", "Unidad", "Stock", "Precio"
		], state="readonly", width=12)
		self.combo_criterio.set("Material")
		self.combo_criterio.pack(side="left", padx=5)
		self.entry_busqueda = tk.Entry(search_frame, font=("Helvetica", 12), fg="#222831", bg="#eeeeee", width=30)
		self.entry_busqueda.pack(side="left", padx=5)
		self.entry_busqueda.bind("<KeyRelease>", self.buscar_material)
		self.combo_criterio.bind("<<ComboboxSelected>>", self.buscar_material)

		# --- TABLA SUPERIOR ---
		tabla_frame = tk.Frame(self.center_frame, bg="#393e46")
		tabla_frame.pack(fill="both", expand=True, padx=10, pady=(10, 5))
		self.tabla = ttk.Treeview(tabla_frame, show="headings", selectmode="browse")
		self.tabla.grid(row=0, column=0, sticky="nsew")
		vsb = ttk.Scrollbar(tabla_frame, orient="vertical", command=self.tabla.yview)
		hsb = ttk.Scrollbar(tabla_frame, orient="horizontal", command=self.tabla.xview)
		self.tabla.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
		vsb.grid(row=0, column=1, sticky="ns")
		hsb.grid(row=1, column=0, sticky="ew")
		tabla_frame.grid_rowconfigure(0, weight=1)
		tabla_frame.grid_columnconfigure(0, weight=1)
		self.tabla.bind("<Double-1>", self.abrir_ventana_detalle)
		self.set_tabla_columnas("materiales")

		# --- BOTONES CRUD EN EL CENTRO ---
		self.botones_frame = tk.Frame(self.center_frame, bg="#393e46")
		self.botones_frame.pack(fill="x", padx=10, pady=(0, 5))
		self.boton_crear_material = tk.Button(self.botones_frame, text="Crear Material", command=self.accion_crear_material, font=("Helvetica", 10, "bold"), bg="#2196F3", fg="#fff")
		self.boton_crear_material.pack(side="left", padx=4)
		self.boton_buscar_material = tk.Button(self.botones_frame, text="Buscar Material", command=self.accion_obtener_material, font=("Helvetica", 10, "bold"), bg="#2196F3", fg="#fff")
		self.boton_buscar_material.pack(side="left", padx=4)
		self.boton_actualizar_material = tk.Button(self.botones_frame, text="Actualizar Material", command=self.accion_actualizar_material, font=("Helvetica", 10, "bold"), bg="#2196F3", fg="#fff")
		self.boton_actualizar_material.pack(side="left", padx=4)
		self.boton_eliminar_material = tk.Button(self.botones_frame, text="Eliminar Material", command=self.accion_eliminar_material, font=("Helvetica", 10, "bold"), bg="#2196F3", fg="#fff")
		self.boton_eliminar_material.pack(side="left", padx=4)
		self.boton_listar_materiales = tk.Button(self.botones_frame, text="Listar Materiales", command=self.accion_listar_materiales, font=("Helvetica", 10, "bold"), bg="#2196F3", fg="#fff")
		self.boton_listar_materiales.pack(side="left", padx=4)

		# --- TABLA INFERIOR (PRESUPUESTO) ---
		presupuesto_frame = tk.Frame(self.center_frame, bg="#393e46")
		presupuesto_frame.pack(fill="x", padx=10, pady=(0, 0))
		tk.Label(presupuesto_frame, text="Presupuesto", font=("Helvetica", 12, "bold"), fg="#fff", bg="#393e46").pack(anchor="w")
		self.tabla_presupuesto = ttk.Treeview(presupuesto_frame, columns=("Material", "Cantidad", "Precio", "Subtotal"), show="headings")
		for col in ("Material", "Cantidad", "Precio", "Subtotal"):
			self.tabla_presupuesto.heading(col, text=col)
			self.tabla_presupuesto.column(col, width=100, anchor="center")
		self.tabla_presupuesto.pack(fill="x")
		self.presupuesto_items = []

		# --- CAMPOS DE ENTRADA DEBAJO DE LA TABLA INFERIOR ---
		entry_frame = tk.Frame(self.center_frame, bg="#393e46")
		entry_frame.pack(fill="x", padx=10, pady=(0, 10))
		tk.Label(entry_frame, text="Material:", font=("Helvetica", 10), fg="#fff", bg="#393e46").pack(side="left", padx=(0, 4))
		self.entry_material = tk.Entry(entry_frame, font=("Helvetica", 10), width=18)
		self.entry_material.pack(side="left", padx=(0, 8))
		tk.Label(entry_frame, text="Cantidad:", font=("Helvetica", 10), fg="#fff", bg="#393e46").pack(side="left", padx=(0, 4))
		self.entry_cantidad = tk.Entry(entry_frame, font=("Helvetica", 10), width=8)
		self.entry_cantidad.pack(side="left", padx=(0, 8))
		tk.Label(entry_frame, text="Precio:", font=("Helvetica", 10), fg="#fff", bg="#393e46").pack(side="left", padx=(0, 4))
		self.entry_precio = tk.Entry(entry_frame, font=("Helvetica", 10), width=10)
		self.entry_precio.pack(side="left", padx=(0, 8))
		self.boton_agregar_presupuesto = tk.Button(entry_frame, text="Agregar", command=self.agregar_a_presupuesto, font=("Helvetica", 10, "bold"), bg="#00adb5", fg="#fff")
		self.boton_agregar_presupuesto.pack(side="left", padx=(10, 0))


	# Elimina la lógica dinámica de botones y columnas, vuelve a la versión fija para materiales

	def abrir_usuarios(self):
		self.set_tabla_columnas("usuarios")
		# Aquí puedes cargar los datos reales de usuarios si los tienes

	def abrir_clientes(self):
		self.set_tabla_columnas("clientes")
		clientes = listar_clientes()
		for c in clientes:
			self.tabla.insert("", "end", values=[c.get(col,"") for col in self.tabla_columnas["clientes"][0]])

	def abrir_presupuestos(self):
		self.set_tabla_columnas("presupuestos")
		presupuestos = listar_presupuestos()
		for p in presupuestos:
			self.tabla.insert("", "end", values=[p.get(col,"") for col in self.tabla_columnas["presupuestos"][0]])

	def abrir_materiales(self):
		self.set_tabla_columnas("materiales")
		self.cargar_materiales()

	def abrir_productos(self):
		self.set_tabla_columnas("productos")
		# Aquí puedes cargar los datos reales de productos si los tienes

	def abrir_facturas(self):
		self.set_tabla_columnas("facturas")
		# Aquí puedes cargar los datos reales de facturas si los tienes

	def abrir_reportes(self):
		self.set_tabla_columnas("reportes")
		# Aquí puedes cargar los datos reales de reportes si los tienes

	def abrir_configuracion(self):
		messagebox.showinfo("Configuración", "Funcionalidad de configuración (placeholder)")

	def cargar_materiales(self):
		self.materiales = listar_materiales()
		for m in self.materiales:
			self.tabla.insert("", "end", values=(m["CodigoMaterial"], m["Nombre"], m["Descripcion"], m["UnidadMedida"], m["StockActual"], m["PrecioActual"]))

	def buscar_material(self, event=None):
		texto = self.entry_busqueda.get().lower()
		criterio = self.combo_criterio.get().lower()
		self.tabla.delete(*self.tabla.get_children())
		for m in self.materiales:
			if criterio == "material" and (texto in m["Nombre"].lower() or texto in m["CodigoMaterial"].lower()):
				self.tabla.insert("", "end", values=(m["CodigoMaterial"], m["Nombre"], m["Descripcion"], m["UnidadMedida"], m["StockActual"], m["PrecioActual"]))
			elif criterio == "código" and texto in m["CodigoMaterial"].lower():
				self.tabla.insert("", "end", values=(m["CodigoMaterial"], m["Nombre"], m["Descripcion"], m["UnidadMedida"], m["StockActual"], m["PrecioActual"]))
			elif criterio == "nombre" and texto in m["Nombre"].lower():
				self.tabla.insert("", "end", values=(m["CodigoMaterial"], m["Nombre"], m["Descripcion"], m["UnidadMedida"], m["StockActual"], m["PrecioActual"]))
			elif criterio == "descripción" and texto in m["Descripcion"].lower():
				self.tabla.insert("", "end", values=(m["CodigoMaterial"], m["Nombre"], m["Descripcion"], m["UnidadMedida"], m["StockActual"], m["PrecioActual"]))
			elif criterio == "unidad" and texto in m["UnidadMedida"].lower():
				self.tabla.insert("", "end", values=(m["CodigoMaterial"], m["Nombre"], m["Descripcion"], m["UnidadMedida"], m["StockActual"], m["PrecioActual"]))
			elif criterio == "stock" and texto in str(m["StockActual"]).lower():
				self.tabla.insert("", "end", values=(m["CodigoMaterial"], m["Nombre"], m["Descripcion"], m["UnidadMedida"], m["StockActual"], m["PrecioActual"]))
			elif criterio == "precio" and texto in str(m["PrecioActual"]).lower():
				self.tabla.insert("", "end", values=(m["CodigoMaterial"], m["Nombre"], m["Descripcion"], m["UnidadMedida"], m["StockActual"], m["PrecioActual"]))

	def abrir_ventana_detalle(self, event=None):
		item = self.tabla.selection()
		if not item:
			return
		vals = self.tabla.item(item[0], "values")
		detalle_win = tk.Toplevel(self)
		detalle_win.title("Detalle del Material")
		detalle_win.configure(bg="#222831")
		detalle_win.grab_set()
		tk.Label(detalle_win, text="Código:", bg="#222831", fg="#fff", font=("Helvetica", 11, "bold")).grid(row=0, column=0, sticky="e", padx=5, pady=5)
		tk.Label(detalle_win, text=vals[0], bg="#222831", fg="#fff", font=("Helvetica", 11)).grid(row=0, column=1, sticky="w", padx=5, pady=5)
		tk.Label(detalle_win, text="Nombre:", bg="#222831", fg="#fff", font=("Helvetica", 11, "bold")).grid(row=1, column=0, sticky="e", padx=5, pady=5)
		tk.Label(detalle_win, text=vals[1], bg="#222831", fg="#fff", font=("Helvetica", 11)).grid(row=1, column=1, sticky="w", padx=5, pady=5)
		tk.Label(detalle_win, text="Descripción:", bg="#222831", fg="#fff", font=("Helvetica", 11, "bold")).grid(row=2, column=0, sticky="e", padx=5, pady=5)
		tk.Label(detalle_win, text=vals[2], bg="#222831", fg="#fff", font=("Helvetica", 11)).grid(row=2, column=1, sticky="w", padx=5, pady=5)
		tk.Label(detalle_win, text="Unidad:", bg="#222831", fg="#fff", font=("Helvetica", 11, "bold")).grid(row=3, column=0, sticky="e", padx=5, pady=5)
		tk.Label(detalle_win, text=vals[3], bg="#222831", fg="#fff", font=("Helvetica", 11)).grid(row=3, column=1, sticky="w", padx=5, pady=5)
		tk.Label(detalle_win, text="Stock:", bg="#222831", fg="#fff", font=("Helvetica", 11, "bold")).grid(row=4, column=0, sticky="e", padx=5, pady=5)
		tk.Label(detalle_win, text=vals[4], bg="#222831", fg="#fff", font=("Helvetica", 11)).grid(row=4, column=1, sticky="w", padx=5, pady=5)
		tk.Label(detalle_win, text="Precio:", bg="#222831", fg="#fff", font=("Helvetica", 11, "bold")).grid(row=5, column=0, sticky="e", padx=5, pady=5)
		tk.Label(detalle_win, text=vals[5], bg="#222831", fg="#fff", font=("Helvetica", 11)).grid(row=5, column=1, sticky="w", padx=5, pady=5)
		tk.Button(detalle_win, text="Cerrar", command=detalle_win.destroy, font=("Helvetica", 10, "bold"), bg="#393e46", fg="#fff").grid(row=6, column=0, columnspan=2, pady=10)

	def agregar_a_presupuesto(self):
		material = self.entry_material.get().strip()
		try:
			cantidad = float(self.entry_cantidad.get())
			precio = float(self.entry_precio.get())
		except Exception:
			messagebox.showerror("Error", "Cantidad y precio deben ser números válidos.")
			return
		if not material:
			messagebox.showerror("Error", "El nombre del material es obligatorio.")
			return
		subtotal = cantidad * precio
		self.tabla_presupuesto.insert("", "end", values=(material, cantidad, precio, subtotal))
		self.presupuesto_items.append({"material": material, "cantidad": cantidad, "precio": precio, "subtotal": subtotal})
		self.entry_material.delete(0, tk.END)
		self.entry_cantidad.delete(0, tk.END)
		self.entry_precio.delete(0, tk.END)

	def exportar_pdf(self):
		messagebox.showinfo("Exportar PDF", "Funcionalidad de exportar a PDF no implementada en este ejemplo.")

	def exportar_excel(self):
		messagebox.showinfo("Exportar Excel", "Funcionalidad de exportar a Excel no implementada en este ejemplo.")

	def guardar_presupuesto(self):
		if not self.presupuesto_items:
			messagebox.showerror("Error", "No hay ítems en el presupuesto.")
			return
		# Simulación: guardar presupuesto y detalles
		try:
			fecha = datetime.datetime.now().strftime("%Y-%m-%d")
			presupuesto = Presupuesto(cliente_id=1, usuario_id=1, fecha_creacion=fecha, fecha_vencimiento=fecha, estado="Pendiente", total_estimado=sum(i["subtotal"] for i in self.presupuesto_items), observaciones="")
			crear_presupuesto(presupuesto)
			# Aquí deberías obtener el ID del presupuesto recién creado
			presupuestos = listar_presupuestos()
			presupuesto_id = presupuestos[-1]["PresupuestoID"] if presupuestos else 1
			for item in self.presupuesto_items:
				detalle = DetallePresupuesto(presupuesto_id, "material", item["material"], item["cantidad"], item["precio"])
				agregar_detalle(detalle)
			messagebox.showinfo("Guardado", "Presupuesto guardado correctamente.")
			self.tabla_presupuesto.delete(*self.tabla_presupuesto.get_children())
			self.presupuesto_items.clear()
		except Exception as e:
			messagebox.showerror("Error", f"Error al guardar presupuesto: {e}")

	def abrir_clientes(self):
		clientes = listar_clientes()
		win = tk.Toplevel(self)
		win.title("Clientes")
		win.configure(bg="#222831")
		cols = ["ClienteID", "Nombre", "CUIT_DNI", "Direccion", "Telefono", "Email", "FechaAlta", "Estado"]
		tree = ttk.Treeview(win, columns=cols, show="headings")
		for col in cols:
			tree.heading(col, text=col)
			tree.column(col, width=120, anchor="center")
		tree.pack(fill="both", expand=True)
		for c in clientes:
			tree.insert("", "end", values=[c.get(col,"") for col in cols])
		tk.Button(win, text="Cerrar", command=win.destroy, font=("Helvetica", 10, "bold"), bg="#393e46", fg="#fff").pack(pady=8)

	def abrir_materiales(self):
		self.cargar_materiales()
		messagebox.showinfo("Materiales", "Materiales recargados.")

	def abrir_presupuestos(self):
		presupuestos = listar_presupuestos()
		win = tk.Toplevel(self)
		win.title("Presupuestos")
		win.configure(bg="#222831")
		cols = ["PresupuestoID", "ClienteID", "UsuarioID", "FechaCreacion", "FechaVencimiento", "Estado", "TotalEstimado", "Observaciones"]
		tree = ttk.Treeview(win, columns=cols, show="headings")
		for col in cols:
			tree.heading(col, text=col)
			tree.column(col, width=120, anchor="center")
		tree.pack(fill="both", expand=True)
		for p in presupuestos:
			tree.insert("", "end", values=[p.get(col,"") for col in cols])
		tk.Button(win, text="Cerrar", command=win.destroy, font=("Helvetica", 10, "bold"), bg="#393e46", fg="#fff").pack(pady=8)

	def abrir_proveedores(self):
		self.set_tabla_columnas("proveedores")
		# Aquí puedes cargar los datos reales de proveedores si los tienes

	def cerrar_sesion(self):
		self.master.destroy()

	def accion_crear_cliente(self):
		messagebox.showinfo("Crear Cliente", "Función para crear cliente (implementa el formulario)")

	def accion_obtener_cliente(self):
		messagebox.showinfo("Obtener Cliente", "Función para obtener cliente por ID (implementa el formulario)")

	def accion_listar_clientes(self):
		self.abrir_clientes()

	def accion_actualizar_cliente(self):
		messagebox.showinfo("Actualizar Cliente", "Función para actualizar cliente (implementa el formulario)")

	def accion_eliminar_cliente(self):
		messagebox.showinfo("Eliminar Cliente", "Función para eliminar cliente (implementa el formulario)")

	def accion_crear_material(self):
		pass
	def accion_obtener_material(self):
		pass
	def accion_actualizar_material(self):
		pass
	def accion_eliminar_material(self):
		pass
	def accion_listar_materiales(self):
		self.abrir_materiales()