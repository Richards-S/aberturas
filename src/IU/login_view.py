import customtkinter as ctk
from config.tema_config import aplicar_config_personalizada
from vista_base import aplicar_estilos_a_formulario
from gestion_acceso.acceso import Acceso
from dao.usuariosDAO import UsuariosDAO
from validaciones.validador_interactivo import Validador, ValidadorInteractivo


class LoginView(ctk.CTkFrame):
    def __init__(self, master, conexion, on_login_success):
        super().__init__(master)
        self.conexion = conexion
        self.on_login_success = on_login_success
        self.grid(row=0, column=0, sticky="nsew")

        self.usuario_dao = UsuariosDAO(conexion)
        self.acceso = Acceso(conexion)

        self.recuperar_contrasena = None
        self.abrir_registro = None

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # 🔹 Crear widgets y aplicar estilos
        self.crear_widgets()
        aplicar_config_personalizada(self)
        aplicar_estilos_a_formulario(self)

    def crear_widgets(self):
        self.contenedor = ctk.CTkFrame(self, fg_color="transparent")
        self.contenedor.grid(row=0, column=0, ipadx=40, ipady=40, padx=80, pady=80)
        self.contenedor.grid_columnconfigure(0, weight=1)

        fuente_titulo = ctk.CTkFont(size=28, weight="bold")
        fuente_label = ctk.CTkFont(size=16)
        fuente_error = ctk.CTkFont(size=12)

        self.titulo = ctk.CTkLabel(self.contenedor, text="Iniciar sesión", font=fuente_titulo)
        self.titulo.grid(row=0, column=0, pady=(10, 30), sticky="n")

        self.label_usuario = ctk.CTkLabel(self.contenedor, text="Email:", font=fuente_label)
        self.label_usuario.grid(row=1, column=0, padx=10, pady=(5, 0), sticky="w")

        self.entry_usuario = ctk.CTkEntry(self.contenedor, width=300)
        self.entry_usuario.grid(row=2, column=0, padx=10, pady=(0, 5), sticky="ew")

        self.label_error_usuario = ctk.CTkLabel(self.contenedor, text="", text_color="red", font=fuente_error)
        self.label_error_usuario.grid(row=3, column=0, padx=10, sticky="w")

        self.label_contrasena = ctk.CTkLabel(self.contenedor, text="Contraseña:", font=fuente_label)
        self.label_contrasena.grid(row=4, column=0, padx=10, pady=(10, 0), sticky="w")

        self.entry_contrasena = ctk.CTkEntry(self.contenedor, show="*", width=300)
        self.entry_contrasena.grid(row=5, column=0, padx=10, pady=(0, 5), sticky="ew")

        self.label_error_contrasena = ctk.CTkLabel(self.contenedor, text="", text_color="red", font=fuente_error)
        self.label_error_contrasena.grid(row=6, column=0, padx=10, sticky="w")

        self.recordar_var = ctk.BooleanVar()
        self.check_recordar = ctk.CTkCheckBox(self.contenedor, text="Recordar sesión", variable=self.recordar_var)
        self.check_recordar.grid(row=7, column=0, padx=10, pady=(10, 0), sticky="w")

        self.boton_login = ctk.CTkButton(self.contenedor, text="Iniciar sesión", command=self.validar_login)
        self.boton_login.grid(row=8, column=0, pady=(25, 10), sticky="n")

        self.label_olvido = ctk.CTkLabel(
            self.contenedor,
            text="¿Olvidaste tu contraseña?",
            text_color="gray",
            cursor="hand2",
            font=ctk.CTkFont(size=13, underline=True)
        )
        self.label_olvido.grid(row=9, column=0, padx=10, pady=(5, 10), sticky="w")
        self.label_olvido.bind("<Button-1>", self._on_click_recuperar)

        self.boton_registro = ctk.CTkButton(
            self.contenedor,
            text="Registrarse como administrador",
            command=self._on_click_registro
        )
        self.boton_registro.grid(row=10, column=0, pady=(10, 0), sticky="n")

    def _on_click_recuperar(self, event=None):
        if callable(self.recuperar_contrasena):
            self.recuperar_contrasena()

    def _on_click_registro(self):
        if callable(self.abrir_registro):
            self.abrir_registro()

    def validar_login(self):
        campos = {
            "usuario": self.entry_usuario.get(),
            "contrasena": self.entry_contrasena.get()
        }

        reglas = {
            "usuario": Validador.es_email_valido,
            "contrasena": Validador.es_contrasena_valida
        }

        errores = {
            "usuario": "Formato de email inválido",
            "contrasena": "Debe tener al menos 6 caracteres, una letra y un número"
        }

        validador = ValidadorInteractivo(formulario=self, reglas=reglas, errores=errores)
        resultado = validador.validar_formulario(campos)
        validador.errores_detectados = resultado
        if resultado:
            validador.mostrar_errores()
            return

        usuario = self.usuario_dao.validar_credenciales(campos["usuario"], campos["contrasena"])
        if usuario:
            if self.recordar_var.get():
                self.guardar_sesion(usuario)
            self.on_login_success(usuario)
        else:
            self.label_error_contrasena.configure(text="❌ Credenciales incorrectas")

    def guardar_sesion(self, usuario):
        with open("sesion.ini", "w") as f:
            f.write(f"{usuario.email}|{usuario.rol}")

