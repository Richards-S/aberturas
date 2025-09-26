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

        ttk.Button(self, text="Aplicar filtros", command=self.aplicar_filtros).pack(pady=10)

        ttk.Separator(self).pack(fill="x", pady=10)

        ttk.Button(self, text="Exportar a CSV", command=self.on_exportar).pack(pady=5)
        ttk.Button(self, text="Ver auditoría", command=self.on_auditar).pack(pady=5)
        ttk.Button(self, text="Editar seleccionado", command=self.on_editar).pack(pady=5)

    def aplicar_filtros(self):
        filtros = {
            "cliente": self.entry_cliente.get(),
            "fecha": self.entry_fecha.get(),
            "estado": self.combo_estado.get()
        }
        self.on_filtrar(filtros)
        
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

        registros = self.dao_presupuesto.filtrar_por(**condiciones)
        self.tree_presupuestos.cargar_datos(registros)

    def exportar_csv(self):
        self.dao_presupuesto.exportar_a_csv("presupuestos.csv")
        messagebox.showinfo("Exportación", "Datos exportados a presupuestos.csv")

    def ver_auditoria(self):
        # Podés abrir una ventana con logs o mostrar en consola
        print("AUDITORÍA: mostrar logs recientes...")

    def editar_seleccionado(self):
        item = self.tree_presupuestos.selection()
        if not item:
            messagebox.showwarning("Sin selección", "Seleccioná un presupuesto para editar")
            return
        valores = self.tree_presupuestos.item(item)["values"]
        presupuesto_id = valores[0]
        entidad = self.dao_presupuesto.obtener_por_id(presupuesto_id)
        self.abrir_editor_emergente(entidad)
