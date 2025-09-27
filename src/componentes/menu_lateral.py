import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class MenuLateral(tk.Frame):
    def __init__(self, master, on_filtrar, on_exportar, on_auditar, on_editar):
        super().__init__(master, width=250, bg="#f0f0f0")
        self.grid(row=0, column=0, rowspan=3, sticky="ns")
        self.grid_propagate(False)
        self.on_filtrar = on_filtrar
        self.on_exportar = on_exportar
        self.on_auditar = on_auditar
        self.on_editar = on_editar
        self.crear_widgets()

    def crear_widgets(self):
        ttk.Label(self, text="Filtros", font=("Arial", 12, "bold")).pack(pady=10)

        self.entry_cliente = ttk.Entry(self)
        self.entry_cliente.pack(pady=5)
        self.entry_cliente.insert(0, "Cliente")

        self.entry_fecha = ttk.Entry(self)
        self.entry_fecha.pack(pady=5)
        self.entry_fecha.insert(0, "Fecha (YYYY-MM-DD)")

        self.combo_estado = ttk.Combobox(self, values=["Pendiente", "Aprobado", "Rechazado"])
        self.combo_estado.pack(pady=5)
        self.combo_estado.set("Estado")

        ttk.Separator(self).pack(fill="x", pady=10)

        ttk.Button(self, text="Exportar a CSV", command=self.on_exportar).pack(pady=5)
        ttk.Button(self, text="Ver auditoría", command=self.on_auditar).pack(pady=5)
        ttk.Button(self, text="Editar seleccionado", command=self.on_editar).pack(pady=5)
        
    def aplicar_filtros(self, filtros):
        cliente = filtros["cliente"]
        fecha = filtros["fecha"]
        estado = filtros["estado"]
        condiciones = {}
        if cliente and cliente != "Cliente":
            condiciones["cliente_id"] = cliente
        if fecha and fecha != "Fecha (YYYY-MM-DD)":
            condiciones["fecha"] = fecha
        if estado and estado != "Estado":
            condiciones["estado"] = estado


