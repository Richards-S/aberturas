import tkinter as tk
from tkinter import ttk
from dao.dao_map import DAO_MAP
from tkinter import Frame, Label, Entry, Button

class Dashboard(tk.Frame):
                
    def __init__(self, parent, usuario=None, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.usuario = usuario
        self.grid(sticky="nsew")
        self.master.title(f"Dashboard Empresarial")

        # --- Configuración de la ventana principal ---
        self.configure(bg="#1e1e1e")  # fondo oscuro
        # --- Configuración del layout base ---
        self.grid_rowconfigure(1, weight=1)      # permite que el contenido vertical se expanda
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(1, weight=1)   # permite que el contenido horizontal se expanda

        # --- Frame del contenido principal ---
        self.content_frame = tk.Frame(self, bg="#1e1e1e")
        self.content_frame.grid(row=0, column=1, sticky="nswe")
        self.content_frame.grid_rowconfigure(1, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)
        
        # --- Barra superior (opcional, para filtros o título) ---
        self.topbar_frame = tk.Frame(self.content_frame, bg="#23272e", height=60)
        self.topbar_frame.grid(row=0, column=1, sticky="ew", padx=12, pady=(12, 6))
        self.topbar_frame.grid_columnconfigure(1, weight=1)
        
        # --- Etiqueta de bienvenida con el nombre del usuario ---
        self.usuario_label = tk.Label(
            self.topbar_frame,
            text=f"Bienvenido",
            font=("Helvetica", 13, "bold"),
            fg="#00ff88",
            bg="#23272e"
        )
        self.usuario_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        # --- Frame del menú lateral ---
        self.menu_frame = tk.Frame(self, bg="#23272e", width=220)
        self.menu_frame.grid(row=0, column=0, rowspan=4, sticky="ns")
        self.menu_frame.grid_propagate(False)  # evita que el frame se achique

        # --- Etiqueta de búsqueda o título ---
        self.search_label = tk.Label(
            self.topbar_frame,
            text="Buscar en",
            font=("Helvetica", 13, "bold"),
            fg="#00ff88",  # verde brillante
            bg="#23272e"
        )
        self.search_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        
        # --- Definición de los ítems del menú ---
        
        self.menu_items = [
            ("Clientes",    ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Facturas",    ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Materiales",  ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Presupuestos",["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Reportes",    ["Generar", "Ver Historial"]),      
            ("Usuarios",    ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Configuración",["Ver", "Actualizar"]),
            ("Proveedores", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Productos",   ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]), 
            ("Ventas",      ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"]),
            ("Auditoría",   ["Ver Logs", "Exportar"]),
            ("DetallePresupuesto", ["Crear", "Buscar", "Listar", "Actualizar", "Eliminar"])
        ]
                
        # Frame para los botones
        self.botones_frame = Frame(self)
        self.botones_frame.pack(fill="x", padx=10, pady=10)

        # Frame para la tabla
        self.content_frame = Frame(self)
        self.content_frame.pack(fill="both", expand=True)

        # Referencias a tabla y frame dinámico
        self.tabla_dinamica = None
        self.frame_dinamica = None

        # Crear botones dinámicos
        self.crear_botones_entidades()

    def crear_botones_entidades(self):
        entidades =  DAO_MAP # Extendé según tu DAO_MAP

        for i, entidad in enumerate(entidades):
            btn = Button(
                self.botones_frame,
                text=entidad,
                command=lambda e=entidad: self.mostrar_tabla(e),
                width=15
            )
            btn.grid(row=0, column=i, padx=5)

    def mostrar_tabla(self, entidad):
        # Obtener datos desde el DAO correspondiente
        datos = DAO_MAP(entidad)
        if not datos:
            print(f"No hay datos disponibles para: {entidad}")
            return

        # Extraer columnas dinámicamente
        columnas = list({key for fila in datos for key in fila.keys()})

        # Destruir tabla anterior si existe
        if self.tabla_dinamica:
            self.tabla_dinamica.destroy()
        if self.frame_dinamica:
            self.frame_dinamica.destroy()

        # Insertar los datos en la tabla
        for fila in datos:
            valores = [fila.get(col, "") for col in columnas]
            self.tabla_dinamica.insert("", "end", values=valores)


if __name__ == "__main__":
    app = Dashboard()
    app.mainloop()

