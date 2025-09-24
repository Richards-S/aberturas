import tkinter as tk
from tkinter import ttk, messagebox
from models.proveedores import Proveedor
from dao.proveedor_dao import ProveedorDAO


class ProveedorForm(tk.Toplevel):
    def __init__(self, master=None, on_save=None):
        super().__init__(master)
        self.title("Nuevo Proveedor")
        self.geometry("400x250")
        self.on_save = on_save
        self.dao = ProveedorDAO()
        self._crear_widgets()

    def _crear_widgets(self):
        # Configurar grid
        self.columnconfigure(1, weight=1)

        # Nombre
        ttk.Label(self, text="Nombre:").grid(
            row=0, column=0, padx=10, pady=10, sticky="w"
        )
        self.nombre_entry = ttk.Entry(self)
        self.nombre_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        # Teléfono
        ttk.Label(self, text="Teléfono:").grid(
            row=1, column=0, padx=10, pady=10, sticky="w"
        )
        self.telefono_entry = ttk.Entry(self)
        self.telefono_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

        # Email
        ttk.Label(self, text="Email:").grid(
            row=2, column=0, padx=10, pady=10, sticky="w"
        )
        self.email_entry = ttk.Entry(self)
        self.email_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        # Estado
        ttk.Label(self, text="Estado:").grid(
            row=3, column=0, padx=10, pady=10, sticky="w"
        )
        self.estado_combo = ttk.Combobox(
            self, values=["activo", "inactivo"], state="readonly"
        )
        self.estado_combo.current(0)
        self.estado_combo.grid(row=3, column=1, padx=10, pady=10, sticky="ew")

        # Botón Guardar
        guardar_btn = ttk.Button(self, text="Guardar", command=self._guardar)
        guardar_btn.grid(row=4, column=0, columnspan=2, pady=20)

    def _guardar(self):
        nombre = self.nombre_entry.get().strip()
        telefono = self.telefono_entry.get().strip()
        email = self.email_entry.get().strip()
        estado = self.estado_combo.get()

        if not nombre or not estado:
            messagebox.showerror("Error", "Nombre y estado son obligatorios.")
            return

        proveedor = Proveedor(
            ProveedorID=None,
            Nombre=nombre,
            Telefono=telefono,
            Email=email,
            Estado=estado,
        )

        self.dao.insertar(proveedor)
        messagebox.showinfo("Éxito", "Proveedor guardado correctamente.")
        if self.on_save:
            self.on_save(proveedor)
        self.destroy()
