import tkinter as tk
from tkinter import messagebox
from models.ventas import Venta


class VentaForm(tk.Toplevel):
    """
    Formulario de alta/edición de venta.
    Valida campos y ejecuta callback al guardar.
    """

    def __init__(self, master, on_save, venta=None):
        super().__init__(master)
        self.title("Venta")
        self.on_save = on_save
        self.venta = venta
        self.build_ui()
        if venta:
            self.cargar_datos(venta)

    def build_ui(self):
        self.label_presupuesto = tk.Label(self, text="Presupuesto ID:")
        self.label_presupuesto.grid(row=0, column=0, sticky="e")
        self.entry_presupuesto = tk.Entry(self)
        self.entry_presupuesto.grid(row=0, column=1)

        self.label_fecha = tk.Label(self, text="Fecha:")
        self.label_fecha.grid(row=1, column=0, sticky="e")
        self.entry_fecha = tk.Entry(self)
        self.entry_fecha.grid(row=1, column=1)

        self.label_total = tk.Label(self, text="Total:")
        self.label_total.grid(row=2, column=0, sticky="e")
        self.entry_total = tk.Entry(self)
        self.entry_total.grid(row=2, column=1)

        self.label_usuario = tk.Label(self, text="Usuario ID:")
        self.label_usuario.grid(row=3, column=0, sticky="e")
        self.entry_usuario = tk.Entry(self)
        self.entry_usuario.grid(row=3, column=1)

        self.label_obs = tk.Label(self, text="Observaciones:")
        self.label_obs.grid(row=4, column=0, sticky="e")
        self.entry_obs = tk.Entry(self)
        self.entry_obs.grid(row=4, column=1)

        self.btn_guardar = tk.Button(self, text="Guardar", command=self.guardar)
        self.btn_guardar.grid(row=5, column=0, columnspan=2, pady=10)

    def cargar_datos(self, venta):
        self.entry_presupuesto.insert(0, venta["PresupuestoID"])
        self.entry_fecha.insert(0, venta["Fecha"])
        self.entry_total.insert(0, venta["Total"])
        self.entry_usuario.insert(0, venta["UsuarioID"])
        self.entry_obs.insert(0, venta["Observaciones"])

    def guardar(self):
        try:
            venta = Venta(
                presupuesto_id=self.entry_presupuesto.get(),
                fecha=self.entry_fecha.get(),
                total=self.entry_total.get(),
                usuario_id=self.entry_usuario.get(),
                observaciones=self.entry_obs.get(),
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        self.on_save(venta)
        self.destroy()
