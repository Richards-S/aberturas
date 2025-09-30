import customtkinter as ctk
from gestion_acceso.acceso import Acceso
from config.tema_config import aplicar_config_personalizada
from vista_base import aplicar_estilos_a_formulario
from theme_manager import ThemeManager

class FormUsuarios(ctk.CTkFrame):
    def __init__(self, master, conexion, controlador):
        super().__init__(master)
        self.conexion = conexion
        self.acceso = Acceso(conexion)
        self.controlador = controlador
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
        fuente_titulo = ctk.CTkFont(size=22, weight="bold")

        self.label_titulo = ctk.CTkLabel(self.contenedor, text="Registro de Administrador", font=fuente_titulo)
        self.label_titulo.grid(row=0, column=0, pady=(10, 20), padx=20)

        self.entry_email = ctk.CTkEntry(self.contenedor, placeholder_text="Email")
        self.entry_email.grid(row=1, column=0, pady=10, padx=20)

        self.entry_password = ctk.CTkEntry(self.contenedor, placeholder_text="Contraseña", show="*")
        self.entry_password.grid(row=2, column=0, pady=10, padx=20)

        self.entry_nombre = ctk.CTkEntry(self.contenedor, placeholder_text="Nombre")
        self.entry_nombre.grid(row=3, column=0, pady=10, padx=20)

        self.boton_registrar = ctk.CTkButton(self.contenedor, text="Registrar", command=self.registrar)
        self.boton_registrar.grid(row=4, column=0, pady=(20, 10), padx=20)

        self.label_mensaje = ctk.CTkLabel(self.contenedor, text="", font=("Arial", 14))
        self.label_mensaje.grid(row=5, column=0, pady=(5, 10), padx=20)
        
        self.boton_volver = ctk.CTkButton(self.contenedor, text="← Volver al login", command=self._on_click_volver)
        self.boton_volver.grid(row=6, column=0, pady=(10, 20))
        print(type(self.boton_volver))



        print("Botón creado:", self.boton_volver.cget("text"))
    def _on_click_volver(self):
        if callable(self.volver_login):
            self.volver_login()
        elif hasattr(self.controlador, "mostrar_login"):
            self.controlador.mostrar_login()

    def registrar(self):
        email = self.entry_email.get().strip()
        password = self.entry_password.get().strip()
        nombre = self.entry_nombre.get().strip()

        if not email or not password or not nombre:
            self.mostrar_mensaje("⚠️ Completá todos los campos", "red")
            return

        if "@" not in email or "." not in email:
            self.mostrar_mensaje("⚠️ Email inválido", "orange")
            return

        if len(password) < 6:
            self.mostrar_mensaje("⚠️ La contraseña debe tener al menos 6 caracteres", "orange")
            return

        if self.acceso.usuarioDAO.buscar_por_email(email):
            self.mostrar_mensaje("⚠️ El email ya está registrado", "orange")
            return

        self.acceso.registrar_admin(email, password, nombre, "Administrador")
        self.mostrar_mensaje("✅ Administrador registrado correctamente", "green")

    def mostrar_mensaje(self, texto, color):
        self.label_mensaje.configure(text=texto, text_color=color)
