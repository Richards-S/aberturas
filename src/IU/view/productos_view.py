import tkinter as tk
from tkinter import messagebox
from models.productos import ProductoTerminado


class ProductoForm(tk.Toplevel):
    """
    Formulario de alta/edición de producto terminado.
    Valida campos y ejecuta callback al guardar.
    """

    def __init__(self, master, on_save, producto=None):
        super().__init__(master)
        self.title("Producto Terminado")
        self.on_save = on_save
        self.producto = producto
        self.build_ui()
        if producto:
            self.cargar_datos(producto)

    def build_ui(self):
        self.label_nombre = tk.Label(self, text="Nombre:")
        self.label_nombre.grid(row=0, column=0, sticky="e")
        self.entry_nombre = tk.Entry(self)
        self.entry_nombre.grid(row=0, column=1)

        self.label_tipo = tk.Label(self, text="Tipo:")
        self.label_tipo.grid(row=1, column=0, sticky="e")
        self.entry_tipo = tk.Entry(self)
        self.entry_tipo.grid(row=1, column=1)

        self.label_alto = tk.Label(self, text="Alto:")
        self.label_alto.grid(row=2, column=0, sticky="e")
        self.entry_alto = tk.Entry(self)
        self.entry_alto.grid(row=2, column=1)

        self.label_ancho = tk.Label(self, text="Ancho:")
        self.label_ancho.grid(row=3, column=0, sticky="e")
        self.entry_ancho = tk.Entry(self)
        self.entry_ancho.grid(row=3, column=1)

        self.label_espesor = tk.Label(self, text="Espesor:")
        self.label_espesor.grid(row=4, column=0, sticky="e")
        self.entry_espesor = tk.Entry(self)
        self.entry_espesor.grid(row=4, column=1)

        self.label_costo = tk.Label(self, text="Costo Producción:")
        self.label_costo.grid(row=5, column=0, sticky="e")
        self.entry_costo = tk.Entry(self)
        self.entry_costo.grid(row=5, column=1)

        self.label_precio = tk.Label(self, text="Precio Venta:")
        self.label_precio.grid(row=6, column=0, sticky="e")
        self.entry_precio = tk.Entry(self)
        self.entry_precio.grid(row=6, column=1)

        self.label_stock = tk.Label(self, text="Stock Actual:")
        self.label_stock.grid(row=7, column=0, sticky="e")
        self.entry_stock = tk.Entry(self)
        self.entry_stock.grid(row=7, column=1)

        self.label_linea = tk.Label(self, text="Línea:")
        self.label_linea.grid(row=8, column=0, sticky="e")
        self.entry_linea = tk.Entry(self)
        self.entry_linea.grid(row=8, column=1)

        self.label_estado = tk.Label(self, text="Estado:")
        self.label_estado.grid(row=9, column=0, sticky="e")
        self.combo_estado = tk.StringVar()
        self.entry_estado = tk.OptionMenu(self, self.combo_estado, "Activo", "Inactivo")
        self.entry_estado.grid(row=9, column=1)

        self.btn_guardar = tk.Button(self, text="Guardar", command=self.guardar)
        self.btn_guardar.grid(row=10, column=0, columnspan=2, pady=10)

    def cargar_datos(self, producto):
        self.entry_nombre.insert(0, producto["Nombre"])
        self.entry_tipo.insert(0, producto["Tipo"])
        self.entry_alto.insert(0, producto["Alto"])
        self.entry_ancho.insert(0, producto["Ancho"])
        self.entry_espesor.insert(0, producto["Espesor"])
        self.entry_costo.insert(0, producto["CostoProduccion"])
        self.entry_precio.insert(0, producto["PrecioVenta"])
        self.entry_stock.insert(0, producto["StockActual"])
        self.entry_linea.insert(0, producto["Linea"])
        self.combo_estado.set(producto["Estado"])

    def guardar(self):
        try:
            producto = ProductoTerminado(
                nombre=self.entry_nombre.get(),
                tipo=self.entry_tipo.get(),
                alto=self.entry_alto.get(),
                ancho=self.entry_ancho.get(),
                espesor=self.entry_espesor.get(),
                costo_produccion=self.entry_costo.get(),
                precio_venta=self.entry_precio.get(),
                stock_actual=self.entry_stock.get(),
                linea=self.entry_linea.get(),
                estado=self.combo_estado.get(),
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        self.on_save(producto)
        self.destroy()
