import customtkinter as ctk
from gestion_acceso.acceso import Acceso
from theme_manager import ThemeManager
from config.tema_config import aplicar_config_personalizada
from vista_base import aplicar_estilos_a_formulario

class CambiarContrasenaView(ctk.CTkFrame):
    def __init__(self, master, conexion):
        super().__init__(master)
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

        self.label_titulo = ctk.CTkLabel(self.contenedor, text="Cambiar contraseña", font=fuente_titulo)
        self.label_titulo.grid(row=0, column=0, pady=(10, 20), padx=20, sticky="n")

        self.entry_email = ctk.CTkEntry(self.contenedor, placeholder_text="Email", width=300)
        self.entry_email.grid(row=1, column=0, pady=(5, 10), padx=20, sticky="ew")

        self.entry_token = ctk.CTkEntry(self.contenedor, placeholder_text="Código recibido", width=300)
        self.entry_token.grid(row=2, column=0, pady=(5, 10), padx=20, sticky="ew")

        self.entry_nueva = ctk.CTkEntry(self.contenedor, placeholder_text="Nueva contraseña", show="*", width=300)
        self.entry_nueva.grid(row=3, column=0, pady=(5, 10), padx=20, sticky="ew")

        self.label_mensaje = ctk.CTkLabel(self.contenedor, text="", text_color="red", font=fuente_mensaje)
        self.label_mensaje.grid(row=4, column=0, pady=(5, 10), padx=20, sticky="w")

        self.boton_cambiar = ctk.CTkButton(self.contenedor, text="Actualizar contraseña", command=self.actualizar)
        self.boton_cambiar.grid(row=5, column=0, pady=(10, 20), padx=20, sticky="n")

        self.boton_volver = ctk.CTkButton(self.contenedor, text="← Volver al login", command=self._on_click_volver)
        self.boton_volver.grid(row=6, column=0, pady=(10, 30), padx=20)

    def _on_click_volver(self):
        if callable(self.volver_login):
            self.volver_login()

    def actualizar(self):
        email = self.entry_email.get().strip()
        token = self.entry_token.get().strip()
        nueva = self.entry_nueva.get().strip()

        if not email or not token or not nueva:
            self.label_mensaje.configure(text="⚠️ Completá todos los campos", text_color="orange")
            return

        if len(nueva) < 6:
            self.label_mensaje.configure(text="⚠️ La contraseña debe tener al menos 6 caracteres", text_color="orange")
            return

        if self.acceso.actualizar_contrasena(email, token, nueva):
            self.label_mensaje.configure(text="✅ Contraseña actualizada", text_color="green")
        else:
            self.label_mensaje.configure(text="❌ Token inválido o email incorrecto", text_color="red")
