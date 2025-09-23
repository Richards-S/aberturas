import tkinter as tk
from tkinter import messagebox
from models.clientes import Cliente


class ClienteForm(tk.Toplevel):
    """
    Formulario de alta/edición de cliente.
    Valida campos y ejecuta callback al guardar.
    """

    def __init__(self, master, on_save, cliente=None):
        super().__init__(master)
        self.title("Cliente")
        self.on_save = on_save
        self.cliente = cliente
        self.build_ui()
        if cliente:
            self.cargar_datos(cliente)

    def build_ui(self):
        self.label_nombre = tk.Label(self, text="Nombre:")
        self.label_nombre.grid(row=0, column=0, sticky="e")
        self.entry_nombre = tk.Entry(self)
        self.entry_nombre.grid(row=0, column=1)

        self.label_cuit = tk.Label(self, text="CUIT/DNI:")
        self.label_cuit.grid(row=1, column=0, sticky="e")
        self.entry_cuit = tk.Entry(self)
        self.entry_cuit.grid(row=1, column=1)

        self.label_direccion = tk.Label(self, text="Dirección:")
        self.label_direccion.grid(row=2, column=0, sticky="e")
        self.entry_direccion = tk.Entry(self)
        self.entry_direccion.grid(row=2, column=1)

        self.label_telefono = tk.Label(self, text="Teléfono:")
        self.label_telefono.grid(row=3, column=0, sticky="e")
        self.entry_telefono = tk.Entry(self)
        self.entry_telefono.grid(row=3, column=1)

        self.label_email = tk.Label(self, text="Email:")
        self.label_email.grid(row=4, column=0, sticky="e")
        self.entry_email = tk.Entry(self)
        self.entry_email.grid(row=4, column=1)

        self.label_estado = tk.Label(self, text="Estado:")
        self.label_estado.grid(row=5, column=0, sticky="e")
        self.combo_estado = tk.StringVar()
        self.entry_estado = tk.OptionMenu(self, self.combo_estado, "Activo", "Inactivo")
        self.entry_estado.grid(row=5, column=1)

        self.btn_guardar = tk.Button(self, text="Guardar", command=self.guardar)
        self.btn_guardar.grid(row=6, column=0, columnspan=2, pady=10)

    def cargar_datos(self, cliente):
        self.entry_nombre.insert(0, cliente["Nombre"])
        self.entry_cuit.insert(0, cliente["CUIT_DNI"])
        self.entry_direccion.insert(0, cliente["Direccion"])
        self.entry_telefono.insert(0, cliente["Telefono"])
        self.entry_email.insert(0, cliente["Email"])
        self.combo_estado.set(cliente["Estado"])

    def guardar(self):
        try:
            cliente = Cliente(
                nombre=self.entry_nombre.get(),
                cuit_dni=self.entry_cuit.get(),
                direccion=self.entry_direccion.get(),
                telefono=self.entry_telefono.get(),
                email=self.entry_email.get(),
                fecha_alta="",
                estado=self.combo_estado.get(),
            )
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return
        self.on_save(cliente)
        self.destroy()
