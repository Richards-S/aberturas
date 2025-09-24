import tkinter as tk
from tkinter import messagebox
from models.materiales import Material


class MaterialForm(tk.Toplevel):
    """
    Formulario de alta/edición de material.
    Valida campos y ejecuta callback al guardar.
    """

    def __init__(self, master, on_save, material=None):
        super().__init__(master)
        self.title("Material")
        self.on_save = on_save
        self.material = material
        self.build_ui()
        if material:
            self.cargar_datos(material)

    def build_ui(self):
        self.label_codigo = tk.Label(self, text="Código (6 alfanuméricos):")
        self.label_codigo.grid(row=0, column=0, sticky="e")
        self.entry_codigo = tk.Entry(self)
        self.entry_codigo.grid(row=0, column=1)

        self.label_nombre = tk.Label(self, text="Nombre:")
        self.label_nombre.grid(row=1, column=0, sticky="e")
        self.entry_nombre = tk.Entry(self)
        self.entry_nombre.grid(row=1, column=1)

        self.label_descripcion = tk.Label(self, text="Descripción:")
        self.label_descripcion.grid(row=2, column=0, sticky="e")
        self.entry_descripcion = tk.Entry(self)
        self.entry_descripcion.grid(row=2, column=1)

        self.label_unidad = tk.Label(self, text="Unidad de Medida:")
        self.label_unidad.grid(row=3, column=0, sticky="e")
        self.entry_unidad = tk.Entry(self)
        self.entry_unidad.grid(row=3, column=1)

        self.label_stock = tk.Label(self, text="Stock Actual:")
        self.label_stock.grid(row=4, column=0, sticky="e")
        self.entry_stock = tk.Entry(self)
        self.entry_stock.grid(row=4, column=1)

        self.label_minimo = tk.Label(self, text="Stock Mínimo:")
        self.label_minimo.grid(row=5, column=0, sticky="e")
        self.entry_minimo = tk.Entry(self)
        self.entry_minimo.grid(row=5, column=1)

        self.label_precio = tk.Label(self, text="Precio Actual:")
        self.label_precio.grid(row=6, column=0, sticky="e")
        self.entry_precio = tk.Entry(self)
        self.entry_precio.grid(row=6, column=1)

        self.label_proveedor = tk.Label(self, text="Proveedor ID:")
        self.label_proveedor.grid(row=7, column=0, sticky="e")
        self.entry_proveedor = tk.Entry(self)
        self.entry_proveedor.grid(row=7, column=1)

        self.label_imagen = tk.Label(self, text="Imagen Perfil:")
        self.label_imagen.grid(row=8, column=0, sticky="e")
        self.entry_imagen = tk.Entry(self)
        self.entry_imagen.grid(row=8, column=1)

        self.label_estado = tk.Label(self, text="Estado:")
        self.label_estado.grid(row=9, column=0, sticky="e")
        self.combo_estado = tk.StringVar()
        self.entry_estado = tk.OptionMenu(self, self.combo_estado, "Activo", "Inactivo")
        self.entry_estado.grid(row=9, column=1)

        self.btn_guardar = tk.Button(self, text="Guardar", command=self.guardar)
        self.btn_guardar.grid(row=10, column=0, columnspan=2, pady=10)

    def cargar_datos(self, material):
        self.entry_codigo.insert(0, material["CodigoMaterial"])
        self.entry_nombre.insert(0, material["Nombre"])
        self.entry_descripcion.insert(0, material["Descripcion"])
        self.entry_unidad.insert(0, material["UnidadMedida"])
        self.entry_stock.insert(0, material["StockActual"])
        self.entry_minimo.insert(0, material["StockMinimo"])
        self.entry_precio.insert(0, material["PrecioActual"])
        self.entry_proveedor.insert(0, material["ProveedorID"])
        self.entry_imagen.insert(0, material["ImagenPerfil"])
        self.combo_estado.set(material["Estado"])

    def guardar(self):
        try:
            material = Material(
                codigo=self.entry_codigo.get(),
                nombre=self.entry_nombre.get(),
                descripcion=self.entry_descripcion.get(),
                unidad_medida=self.entry_unidad.get(),
                stock_actual=self.entry_stock.get(),
                stock_minimo=self.entry_minimo.get(),
                precio_actual=self.entry_precio.get(),
                proveedor_id=self.entry_proveedor.get(),
                imagen_perfil=self.entry_imagen.get(),
                estado=self.combo_estado.get(),
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        self.on_save(material)
        self.destroy()
