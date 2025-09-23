import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


class ReporteForm(tk.Toplevel):
    def __init__(self, master=None, on_generar=None):
        super().__init__(master)
        self.title("Generar Reporte")
        self.geometry("400x250")
        self.on_generar = on_generar
        self._crear_widgets()

    def _crear_widgets(self):
        self.columnconfigure(1, weight=1)

        # Tipo de reporte
        ttk.Label(self, text="Tipo de reporte:").grid(
            row=0, column=0, padx=10, pady=10, sticky="w"
        )
        self.tipo_combo = ttk.Combobox(
            self, values=["Ventas", "Facturas", "Presupuestos"], state="readonly"
        )
        self.tipo_combo.current(0)
        self.tipo_combo.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        # Fecha desde
        ttk.Label(self, text="Desde (YYYY-MM-DD):").grid(
            row=1, column=0, padx=10, pady=10, sticky="w"
        )
        self.fecha_desde_entry = ttk.Entry(self)
        self.fecha_desde_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        # Fecha hasta
        ttk.Label(self, text="Hasta (YYYY-MM-DD):").grid(
            row=2, column=0, padx=10, pady=10, sticky="w"
        )
        self.fecha_hasta_entry = ttk.Entry(self)
        self.fecha_hasta_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        # Botón generar
        generar_btn = ttk.Button(self, text="Generar", command=self._generar)
        generar_btn.grid(row=3, column=0, columnspan=2, pady=20)

    def _generar(self):
        tipo = self.tipo_combo.get()
        fecha_desde = self.fecha_desde_entry.get().strip()
        fecha_hasta = self.fecha_hasta_entry.get().strip()

        # Validación básica
        try:
            desde = datetime.strptime(fecha_desde, "%Y-%m-%d")
            hasta = datetime.strptime(fecha_hasta, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "Las fechas deben tener formato YYYY-MM-DD.")
            return

        if desde > hasta:
            messagebox.showerror(
                "Error", "La fecha 'desde' no puede ser mayor que 'hasta'."
            )
            return

        # Callback para procesar el reporte
        if self.on_generar:
            self.on_generar(tipo, fecha_desde, fecha_hasta)

        self.destroy()
