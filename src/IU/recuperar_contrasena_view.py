import customtkinter as ctk
from gestion_acceso.acceso import Acceso
from config.tema_config import aplicar_config_personalizada
from vista_base import aplicar_estilos_a_formulario
from theme_manager import ThemeManager

class RecuperarContrasenaView(ctk.CTkFrame):
    def __init__(self, master, conexion, controlador):
        super().__init__(master)
        self.controlador = controlador
        self.acceso = Acceso(conexion)
        self.volver_login = None

        self.grid(row=0, column=0, sticky="nsew")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # 🔹 Contenedor visual
        self.contenedor = ctk.CTkFrame(self, fg_color="transparent")
        self.contenedor.grid(row=0, column=0, padx=80, pady=60, sticky="nsew")
        self.contenedor.grid_columnconfigure(0, weight=1)

        # 🔹 Crear widgets y aplicar estilo
        self.crear_widgets()
        aplicar_config_personalizada(self)
        aplicar_estilos_a_formulario(self)
        ThemeManager.registrar_vista(self)

    def crear_widgets(self):
        fuente_titulo = ctk.CTkFont(size=24, weight="bold")
        fuente_mensaje = ctk.CTkFont(size=13)

        self.label_titulo = ctk.CTkLabel(self.contenedor, text="Recuperar contraseña", font=fuente_titulo)
        self.label_titulo.grid(row=0, column=0, pady=(10, 20), padx=20, sticky="n")

        self.entry_email = ctk.CTkEntry(self.contenedor, placeholder_text="Email registrado", width=300)
        self.entry_email.grid(row=1, column=0, pady=(5, 10), padx=20, sticky="ew")

        self.label_mensaje = ctk.CTkLabel(self.contenedor, text="", text_color="red", font=fuente_mensaje)
        self.label_mensaje.grid(row=2, column=0, pady=(5, 10), padx=20, sticky="w")

        self.boton_enviar = ctk.CTkButton(self.contenedor, text="Enviar código", command=self.enviar_codigo)
        self.boton_enviar.grid(row=3, column=0, pady=(10, 20), padx=20, sticky="n")

        self.boton_ya_tengo_codigo = ctk.CTkButton(
            self.contenedor, text="¿Ya tenés el código?", command=self.ir_a_cambio
        )
        self.boton_ya_tengo_codigo.grid(row=4, column=0, pady=(5, 20), padx=20, sticky="n")

        self.boton_volver = ctk.CTkButton(self.contenedor, text="← Volver al login", command=self._on_click_volver)
        self.boton_volver.grid(row=5, column=0, pady=(10, 30), padx=20)

    def _on_click_volver(self):
        if callable(self.volver_login):
            self.volver_login()
        elif hasattr(self.controlador, "mostrar_login"):
            self.controlador.mostrar_login()

    def enviar_codigo(self):
        email = self.entry_email.get().strip()
        if not email:
            self.label_mensaje.configure(text="⚠️ Ingresá tu email", text_color="orange")
            return

        if self.acceso.recuperar_contrasena(email):
            self.label_mensaje.configure(text="📧 Código enviado al email", text_color="green")
        else:
            self.label_mensaje.configure(text="❌ Email no registrado", text_color="red")

    def ir_a_cambio(self):
        if hasattr(self.controlador, "mostrar_cambio_contrasena"):
            self.controlador.mostrar_cambio_contrasena()
