import customtkinter as ctk

import customtkinter as ctk
from src.validaciones.validador_interactivo import ValidadorInteractivo, Validador
from config.tema_config import config_actual
from src.vista_base import aplicar_estilos_a_formulario

class LoginView(ctk.CTkFrame):
    def __init__(self, master, conexion, on_login_success):
        super().__init__(master)
        self.conexion = conexion
        self.on_login_success = on_login_success
        self.grid(row=0, column=0, sticky="nsew")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.crear_widgets()
        aplicar_estilos_a_formulario(self)

    def crear_widgets(self):
        contenedor = ctk.CTkFrame(self, fg_color="transparent")
        contenedor.grid(row=0, column=0, ipadx=40, ipady=40, padx=80, pady=80)
        contenedor.grid_columnconfigure(0, weight=1)

        fuente_titulo = ctk.CTkFont(size=28, weight="bold")
        fuente_label = ctk.CTkFont(size=16)
        fuente_error = ctk.CTkFont(size=12)

        # Título
        self.titulo = ctk.CTkLabel(contenedor, text="Iniciar sesión", font=fuente_titulo)
        self.titulo.grid(row=0, column=0, pady=(10, 30), sticky="n")

        # Email
        self.label_usuario = ctk.CTkLabel(contenedor, text="Email:", font=fuente_label)
        self.label_usuario.grid(row=1, column=0, padx=10, pady=(5, 0), sticky="w")

        self.entry_usuario = ctk.CTkEntry(contenedor, width=300)
        self.entry_usuario.grid(row=2, column=0, padx=10, pady=(0, 5), sticky="ew")

        self.label_error_usuario = ctk.CTkLabel(contenedor, text="", text_color="red", font=fuente_error)
        self.label_error_usuario.grid(row=3, column=0, padx=10, sticky="w")

        # Contraseña
        self.label_contrasena = ctk.CTkLabel(contenedor, text="Contraseña:", font=fuente_label)
        self.label_contrasena.grid(row=4, column=0, padx=10, pady=(10, 0), sticky="w")

        self.entry_contrasena = ctk.CTkEntry(contenedor, show="*", width=300)
        self.entry_contrasena.grid(row=5, column=0, padx=10, pady=(0, 5), sticky="ew")

        self.label_error_contrasena = ctk.CTkLabel(contenedor, text="", text_color="red", font=fuente_error)
        self.label_error_contrasena.grid(row=6, column=0, padx=10, sticky="w")

        # Recordar sesión
        self.recordar_var = ctk.BooleanVar()
        self.check_recordar = ctk.CTkCheckBox(contenedor, text="Recordar sesión", variable=self.recordar_var)
        self.check_recordar.grid(row=7, column=0, padx=10, pady=(10, 0), sticky="w")

        # Botón iniciar sesión
        self.boton_login = ctk.CTkButton(contenedor, text="Iniciar sesión", command=self.validar_login)
        self.boton_login.grid(row=8, column=0, pady=(25, 10), sticky="n")

        # Recuperar contraseña
        self.label_olvido = ctk.CTkLabel(
            contenedor,
            text="¿Olvidaste tu contraseña?",
            text_color="gray",
            cursor="hand2",
            font=ctk.CTkFont(size=13, underline=True)
        )
        self.label_olvido.grid(row=9, column=0, padx=10, pady=(5, 10), sticky="w")
        self.label_olvido.bind("<Button-1>", lambda e: self.recuperar_contrasena())

        # Registro administrador
        self.boton_registro = ctk.CTkButton(contenedor, text="Registrarse como administrador", command=self.abrir_registro)
        self.boton_registro.grid(row=10, column=0, pady=(10, 0), sticky="n")

        # Validador interactivo
    def validar_login(self):
        campos = {
            "usuario": self.entry_usuario.get(),
            "contrasena": self.entry_contrasena.get()
        }
       """ errores = self.validador.validar_formulario(campos)
        if errores:
            return

        #usuario = self.usuario_dao.validar_credenciales(campos["usuario"], campos["contrasena"])
        if usuario:
            if self.recordar_var.get():
                self.guardar_sesion(usuario)
            self.on_login_success(usuario.rol)
        else:
            self.label_error_contrasena.configure(text="Credenciales inválidas")"""

    def guardar_sesion(self, usuario):
        # Ejemplo: guardar en archivo .ini o tabla de sesión
        with open("sesion.ini", "w") as f:
            f.write(f"{usuario.email}|{usuario.rol}")

    def recuperar_contrasena(self):
        # Podés abrir una vista o lanzar un popup
        print("🔐 Abrir recuperación")

    def abrir_registro(self):
        # Podés abrir una vista generada por tu generador


        #en revision
        #from generador.formulario_generator import FormularioGenerator
        #FormularioGenerator.crear_formulario("Usuario", rol="admin", modo="registro")





"""class LoginView(ctk.CTkFrame):
    def __init__(self, master, conexion, on_login_success):
        super().__init__(master)
        self.conexion = conexion
        self.on_login_success = on_login_success
        self.grid(row=0, column=0, sticky="nsew")

        # Centrar contenido vertical y horizontal
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.crear_widgets()

    def crear_widgets(self):
        # Contenedor interno centrado y más amplio
        contenedor = ctk.CTkFrame(self, fg_color="transparent")
        contenedor.grid(row=0, column=0, ipadx=40, ipady=40, padx=80, pady=80)
        contenedor.grid_columnconfigure(0, weight=1)

        # Fuente destacada para el título
        fuente_titulo = ctk.CTkFont(size=28, weight="bold")
        fuente_label = ctk.CTkFont(size=16)
        fuente_entry = ctk.CTkFont(size=14)
        fuente_boton = ctk.CTkFont(size=15)

        # Título centrado y destacado
        self.titulo = ctk.CTkLabel(
            contenedor,
            text="Iniciar sesión",
            font=fuente_titulo,
            anchor="center",
            justify="center"
        )
        self.titulo.grid(row=0, column=0, pady=(10, 30), sticky="n")

        # Usuario
        self.label_usuario = ctk.CTkLabel(contenedor, text="Usuario:", font=fuente_label)
        self.label_usuario.grid(row=1, column=0, padx=10, pady=(10, 0), sticky="w")

        self.entry_usuario = ctk.CTkEntry(contenedor, width=300, font=fuente_entry)
        self.entry_usuario.grid(row=2, column=0, padx=10, pady=(0, 15), sticky="ew")

        # Contraseña
        self.label_contrasena = ctk.CTkLabel(contenedor, text="Contraseña:", font=fuente_label)
        self.label_contrasena.grid(row=3, column=0, padx=10, pady=(10, 0), sticky="w")

        self.entry_contrasena = ctk.CTkEntry(contenedor, show="*", width=300, font=fuente_entry)
        self.entry_contrasena.grid(row=4, column=0, padx=10, pady=(0, 15), sticky="ew")

        # Botón iniciar sesión centrado
        self.boton_login = ctk.CTkButton(
            contenedor,
            text="Iniciar sesión",
            font=fuente_boton,
            command=lambda: self.on_login_success("admin")
        )
        self.boton_login.grid(row=5, column=0, pady=(25, 15), sticky="n")

        # Label tipo enlace para recuperación
        self.label_olvido = ctk.CTkLabel(
            contenedor,
            text="¿Olvidaste tu contraseña?",
            text_color="gray",
            cursor="hand2",
            font=ctk.CTkFont(size=13, underline=True)
        )
        self.label_olvido.grid(row=6, column=0, padx=10, pady=(5, 10), sticky="w")
        self.label_olvido.bind("<Button-1>", lambda e: self.recuperar_contrasena())


    def recuperar_contrasena(self):
        print("🔐 Abrir formulario de recuperación")"""



