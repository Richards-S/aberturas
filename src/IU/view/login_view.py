import tkinter as tk
from tkinter import ttk
from vista_base import aplicar_estilos
from config.tema_config import (
    config_actual,
    aplicar_config_personalizada,
    cargar_tema_desde_ini,
    guardar_tema_en_ini
)

class LoginView(ttk.Frame):
    def __init__(self, master, conexion, on_login_success):
        super().__init__(master)
        self.conexion = conexion
        self.on_login_success = on_login_success
        self.configure(borderwidth=2, relief="solid")
        self.configure(style="Fondo.TFrame")  # Aplica fondo del tema
        self.crear_widgets()
        print("creando widget")

    def cambiar_tema(self, event=None):
        nuevo_tema = self.selector_tema.get()
        aplicar_config_personalizada(nuevo_tema)
        guardar_tema_en_ini(nuevo_tema)
        aplicar_estilos()
        self.master.configure(config_actual["fondo"])

    def crear_widgets(self):
        print("Creando widgets del login")

        # Etiqueta de usuario
        self.label_usuario = ttk.Label(self, text="Usuario:", style="Texto.TLabel")
        self.label_usuario.grid(row=0, column=0, padx=10, pady=10, sticky="w")

        # Entrada de usuario
        self.entry_usuario = ttk.Entry(self, style="Entrada.TEntry")
        self.entry_usuario.grid(row=0, column=1, padx=10, pady=10)

        # Etiqueta de contraseña
        self.label_contrasena = ttk.Label(self, text="Contraseña:", style="Texto.TLabel")
        self.label_contrasena.grid(row=1, column=0, padx=10, pady=10, sticky="w")

        # Entrada de contraseña
        self.entry_contrasena = ttk.Entry(self, show="*", style="Entrada.TEntry")
        self.entry_contrasena.grid(row=1, column=1, padx=10, pady=10)

        # Botón de login simulado
        self.boton_login = ttk.Button(
            self,
            text="Simular login",
            style="Boton.TButton",
            command=lambda: self.on_login_success("admin")
        )
        self.boton_login.grid(row=2, column=0, columnspan=2, pady=20)

        # Selector de tema
        self.selector_tema = ttk.Combobox(
            self,
            values=["oscuro", "claro", "profesional"],
            style="Entrada.TCombobox"
        )
        self.selector_tema.set(config_actual.get("nombre", "oscuro"))
        self.selector_tema.grid(row=3, column=0, columnspan=2, padx=10, pady=10)
        self.selector_tema.bind("<<ComboboxSelected>>", self.cambiar_tema)

        # Expande el frame
        self.grid_rowconfigure(4, weight=1)
        self.grid_columnconfigure(1, weight=1)





