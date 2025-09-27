import tkinter as tk
from utils.sesion import guardar_sesion, cargar_sesion
from utils.usuarios import credenciales_validas
from estilos.chek_estilo import crear_check
from estilos.componente_estilos import aplicar_estilos_generales
from componentes.iu import *

class LoginView(ttk.Frame):
    def __init__(self, master, conexion, on_login_success=None):
        super().__init__(master)
        self.conexion = conexion  # DAO
        self.on_login_success = on_login_success

        self.var_usuario = tk.StringVar()
        self.var_contraseña = tk.StringVar()
        self.var_recordar = tk.BooleanVar()

        self._construir_ui()

    def _construir_ui(self):
        aplicar_estilos_generales()
        
        form_frame = ttk.Frame(self)
        form_frame.grid(row=0, column=0, padx=20, pady=20)
        form_frame.columnconfigure(0, weight=1)

        crear_label(form_frame, "Usuario", fila=0, columna=0, padx=40, pady=(0, 4))
        crear_entry(form_frame, self.var_usuario, fila=1, columna=0, padx=40)

        crear_label(form_frame, "Contraseña", fila=2, columna=0, padx=40, pady=(12, 4))
        crear_entry(form_frame, self.var_contraseña, fila=3, columna=0, padx=40)
        crear_check(form_frame, "Recordar sesión", self.var_recordar, fila=4, columna=0, padx=40, pady=(12, 0))
        crear_boton(form_frame, "Ingresar", self.validar_credenciales, fila=5, columna=0, padx=40, pady=(16, 0))

    def validar_credenciales(self):
        usuario = self.var_usuario.get()
        contraseña = self.var_contraseña.get()

        if self.conexion.validar_usuario(usuario, contraseña):
            if self.var_recordar.get():
                print("Sesión recordada para:", usuario)  # Aquí podrías guardar en archivo
            if self.on_login_success:
                self.on_login_success(usuario)
        else:
            print("Credenciales inválidas")


