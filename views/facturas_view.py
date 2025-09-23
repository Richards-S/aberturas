import tkinter as tk
from tkinter import messagebox
from models.facturas import Factura


class FacturaForm(tk.Toplevel):
    """
    Formulario de alta/edición de factura.
    Valida campos y ejecuta callback al guardar.
    """

    def __init__(self, master, on_save, factura=None):
        super().__init__(master)
        self.title("Factura")
        self.on_save = on_save
        self.factura = factura
        self.build_ui()
        if factura:
            self.cargar_datos(factura)

    def build_ui(self):
        self.label_venta = tk.Label(self, text="Venta ID:")
        self.label_venta.grid(row=0, column=0, sticky="e")
        self.entry_venta = tk.Entry(self)
        self.entry_venta.grid(row=0, column=1)

        self.label_cliente = tk.Label(self, text="Cliente ID:")
        self.label_cliente.grid(row=1, column=0, sticky="e")
        self.entry_cliente = tk.Entry(self)
        self.entry_cliente.grid(row=1, column=1)

        self.label_emision = tk.Label(self, text="Fecha Emisión:")
        self.label_emision.grid(row=2, column=0, sticky="e")
        self.entry_emision = tk.Entry(self)
        self.entry_emision.grid(row=2, column=1)

        self.label_vencimiento = tk.Label(self, text="Fecha Vencimiento:")
        self.label_vencimiento.grid(row=3, column=0, sticky="e")
        self.entry_vencimiento = tk.Entry(self)
        self.entry_vencimiento.grid(row=3, column=1)

        self.label_monto = tk.Label(self, text="Monto Total:")
        self.label_monto.grid(row=4, column=0, sticky="e")
        self.entry_monto = tk.Entry(self)
        self.entry_monto.grid(row=4, column=1)

        self.label_estado = tk.Label(self, text="Estado Pago:")
        self.label_estado.grid(row=5, column=0, sticky="e")
        self.combo_estado = tk.StringVar()
        self.entry_estado = tk.OptionMenu(
            self, self.combo_estado, "Pendiente", "Pagado", "Vencido", "Parcial"
        )
        self.entry_estado.grid(row=5, column=1)

        self.label_metodo = tk.Label(self, text="Método Pago:")
        self.label_metodo.grid(row=6, column=0, sticky="e")
        self.entry_metodo = tk.Entry(self)
        self.entry_metodo.grid(row=6, column=1)

        self.label_obs = tk.Label(self, text="Observaciones:")
        self.label_obs.grid(row=7, column=0, sticky="e")
        self.entry_obs = tk.Entry(self)
        self.entry_obs.grid(row=7, column=1)

        self.btn_guardar = tk.Button(self, text="Guardar", command=self.guardar)
        self.btn_guardar.grid(row=8, column=0, columnspan=2, pady=10)

    def cargar_datos(self, factura):
        self.entry_venta.insert(0, factura["VentaID"])
        self.entry_cliente.insert(0, factura["ClienteID"])
        self.entry_emision.insert(0, factura["FechaEmision"])
        self.entry_vencimiento.insert(0, factura["FechaVencimiento"])
        self.entry_monto.insert(0, factura["MontoTotal"])
        self.combo_estado.set(factura["EstadoPago"])
        self.entry_metodo.insert(0, factura["MetodoPago"])
        self.entry_obs.insert(0, factura["Observaciones"])

    def guardar(self):
        try:
            factura = Factura(
                venta_id=self.entry_venta.get(),
                cliente_id=self.entry_cliente.get(),
                fecha_emision=self.entry_emision.get(),
                fecha_vencimiento=self.entry_vencimiento.get(),
                monto_total=self.entry_monto.get(),
                estado_pago=self.combo_estado.get(),
                metodo_pago=self.entry_metodo.get(),
                observaciones=self.entry_obs.get(),
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        self.on_save(factura)
        self.destroy()
