import customtkinter as ctk
from IU.login_view import LoginController
from IU.form_usuarios import RegistroController
from IU.recuperar_contrasena_view import RecuperarController
from IU.cambiar_contrasena_view import CambioController
from validaciones.validador_interactivo import Validador, ValidadorInteractivo

class VistaManager:
    def __init__(self, contenedor, conexion, aplicar_tema=None):
        self.contenedor = contenedor
        self.conexion = conexion
        self.aplicar_tema = aplicar_tema
        self.contenedor.grid_rowconfigure(0, weight=0) 
        self.contenedor.grid_columnconfigure(0, weight=1) 
        
        # Controladores
        self.login_controller = LoginController(conexion)
        self.registro_controller = RegistroController(conexion)
        self.recuperar_controller = RecuperarController(conexion)
        self.cambio_controller = CambioController(conexion)

        # Callbacks externos
        self.on_login_success = None
        self.abrir_registro = None
        self.recuperar_contrasena = None
        self.volver_login = None

        # Estado visual
        self.widgets = {}
        self.modo_actual = None

        self._crear_widgets()
        self.widgets["titulo_login"] = ctk.CTkLabel(self.contenedor, text="Inicio de sesión", font=("Arial", 50, "bold"))
        self.widgets["titulo_registro"] = ctk.CTkLabel(self.contenedor, text="Registro de usuario", font=("Arial", 30, "bold"))
        self.widgets["titulo_recuperar"] = ctk.CTkLabel(self.contenedor, text="Recuperar contraseña", font=("Arial", 30, "bold"))
        self.widgets["titulo_cambio"] = ctk.CTkLabel(self.contenedor, text="Cambiar contraseña", font=("Arial", 30, "bold"))

        if self.aplicar_tema:
            for w in self.widgets.values():
                self.aplicar_tema(w)

        self.mostrar_modo("login")

    def _crear_widgets(self):
        self.widgets["email"] = ctk.CTkEntry(self.contenedor, placeholder_text="Email")
        self.widgets["password"] = ctk.CTkEntry(self.contenedor, placeholder_text="Contraseña", show="*")
        self.widgets["boton_login"] = ctk.CTkButton(self.contenedor, text="Iniciar sesión", command=self.validar_login)
        self.widgets["mensaje_login"] = ctk.CTkLabel(self.contenedor, text="", text_color="red")

        self.widgets["btn_ir_registro"] = ctk.CTkButton(
            self.contenedor, text="Registrarse",
            command=lambda: self.abrir_registro() if self.abrir_registro else None
        )
        self.widgets["btn_ir_recuperar"] = ctk.CTkButton(
        self.contenedor, text="¿Olvidaste tu contraseña?",
        command=lambda: self.recuperar_contrasena() if self.recuperar_contrasena else None
        )
        self.widgets["btn_volver_login"] = ctk.CTkButton(
        self.contenedor, text="← Volver",
        command=lambda: self.volver_login() if self.volver_login else None
        )

        # Registro
        self.widgets["label_nombre"] = ctk.CTkLabel(self.contenedor, text="Nombre")
        self.widgets["nombre"] = ctk.CTkEntry(self.contenedor, placeholder_text="Nombre")

        self.widgets["label_email_registro"] = ctk.CTkLabel(self.contenedor, text="Email")
        self.widgets["email_registro"] = ctk.CTkEntry(self.contenedor, placeholder_text="Email")

        self.widgets["label_password_registro"] = ctk.CTkLabel(self.contenedor, text="Contraseña")
        self.widgets["password_registro"] = ctk.CTkEntry(self.contenedor, placeholder_text="Contraseña", show="*")

        self.widgets["label_confirmar_registro"] = ctk.CTkLabel(self.contenedor, text="Confirmar contraseña")
        self.widgets["confirmar_registro"] = ctk.CTkEntry(self.contenedor, placeholder_text="Confirmar contraseña", show="*")

        self.widgets["boton_registro"] = ctk.CTkButton(self.contenedor, text="Registrarse", command=self.registrar_usuario)

        # Recuperar
        self.widgets["label_recuperar_email"] = ctk.CTkLabel(self.contenedor, text="Email para recuperar")
        self.widgets["recuperar_email"] = ctk.CTkEntry(self.contenedor, placeholder_text="Email para recuperar")

        self.widgets["boton_recuperar"] = ctk.CTkButton(self.contenedor, text="Enviar código", command=self.enviar_codigo)
        self.widgets["mensaje_recuperar"] = ctk.CTkLabel(self.contenedor, text="", text_color="red")
        self.widgets["boton_ir_a_cambio"] = ctk.CTkButton(self.contenedor, text="¿Ya tenés el código?", command=lambda: self.mostrar_modo("cambio"))

        # Cambio de contraseña
        self.widgets["label_email_cambio"] = ctk.CTkLabel(self.contenedor, text="Email")
        self.widgets["email_cambio"] = ctk.CTkEntry(self.contenedor, placeholder_text="Email")

        self.widgets["label_token_cambio"] = ctk.CTkLabel(self.contenedor, text="Código recibido")
        self.widgets["token_cambio"] = ctk.CTkEntry(self.contenedor, placeholder_text="Código recibido")

        self.widgets["label_nueva_cambio"] = ctk.CTkLabel(self.contenedor, text="Nueva contraseña")
        self.widgets["nueva_cambio"] = ctk.CTkEntry(self.contenedor, placeholder_text="Nueva contraseña", show="*")

        self.widgets["label_confirmar_cambio"] = ctk.CTkLabel(self.contenedor, text="Confirmar contraseña")
        self.widgets["confirmar_cambio"] = ctk.CTkEntry(self.contenedor, placeholder_text="Confirmar contraseña", show="*")

        self.widgets["boton_cambiar"] = ctk.CTkButton(self.contenedor, text="Actualizar contraseña", command=self.actualizar_contrasena)
        self.widgets["mensaje_cambio"] = ctk.CTkLabel(self.contenedor, text="", text_color="red")

        # Ocultar todos inicialmente
        for w in self.widgets.values():
            w.grid_remove()

        # Aplicar tema si corresponde
        if self.aplicar_tema:
            self.aplicar_tema(self.contenedor)
            for w in self.widgets.values():
                self.aplicar_tema(w)

    def mostrar_modo(self, modo):
        self.modo_actual = modo

        # Ocultar todos
        for w in self.widgets.values():
            w.grid_remove()

        # Título principal
        if modo == "login":
            self.widgets["titulo_login"].grid(row=0, column=0, pady=(20, 10), sticky="n")

            self.widgets["email"].configure(width=300)
            self.widgets["email"].grid(row=1, column=0, pady=5)

            self.widgets["password"].configure(width=300)
            self.widgets["password"].grid(row=2, column=0, pady=5)

            self.widgets["boton_login"].grid(row=3, column=0, pady=15)
            self.widgets["btn_ir_registro"].grid(row=4, column=0, pady=5)
            self.widgets["btn_ir_recuperar"].grid(row=5, column=0, pady=5)

        #widget registro
        elif modo == "registro":
            self.widgets["titulo_registro"].grid(row=0, column=0, pady=(20, 10), sticky="n")

            self.widgets["nombre"].configure(width=300)
            self.widgets["nombre"].grid(row=1, column=0, pady=5)

            self.widgets["email_registro"].configure(width=300)
            self.widgets["email_registro"].grid(row=2, column=0, pady=5)

            self.widgets["password_registro"].configure(width=300)
            self.widgets["password_registro"].grid(row=3, column=0, pady=5)

            self.widgets["confirmar_registro"].configure(width=300)
            self.widgets["confirmar_registro"].grid(row=4, column=0, pady=5)

            self.widgets["boton_registro"].grid(row=5, column=0, pady=(10, 5))
            self.widgets["btn_volver_login"].grid(row=6, column=0, pady=(5, 0))

        #widget recuperar
        elif modo == "recuperar":
            self.widgets["titulo_recuperar"].grid(row=0, column=0, pady=(20, 10), sticky="n")

            self.widgets["recuperar_email"].configure(width=300)
            self.widgets["recuperar_email"].grid(row=1, column=0, pady=5)

            self.widgets["boton_recuperar"].grid(row=2, column=0, pady=10)
            self.widgets["boton_ir_a_cambio"].grid(row=3, column=0, pady=5)
            self.widgets["btn_volver_login"].grid(row=4, column=0, pady=5)

        #widg
        elif modo == "cambio":
            self.widgets["titulo_cambio"].grid(row=0, column=0, pady=(20, 10), sticky="n")

            self.widgets["email_cambio"].configure(width=300)
            self.widgets["email_cambio"].grid(row=1, column=0, pady=5)

            self.widgets["token_cambio"].configure(width=400)
            self.widgets["token_cambio"].grid(row=2, column=0, pady=5)

            self.widgets["nueva_cambio"].configure(width=300)
            self.widgets["nueva_cambio"].grid(row=3, column=0, pady=5)

            self.widgets["confirmar_cambio"].configure(width=300)
            self.widgets["confirmar_cambio"].grid(row=4, column=0, pady=5)

            self.widgets["boton_cambiar"].grid(row=5, column=0, pady=10)
            self.widgets["btn_volver_login"].grid(row=6, column=0, pady=5)

    #validar login y acceder
    def validar_login(self):
        campos = {
            "usuario": self.widgets["email"].get(),
            "contrasena": self.widgets["password"].get()
        }

        validador = ValidadorInteractivo(
            reglas={
                "usuario": Validador.es_email_valido,
                "contrasena": Validador.es_contrasena_valida
            },
            errores={
                "usuario": "Formato de email inválido",
                "contrasena": "Debe tener al menos 6 caracteres, una letra y un número"
            }
        )

        errores = validador.validar_formulario(campos, widgets=self.widgets)

        if errores:
            self.widgets["mensaje_login"].configure(text="❌ Credenciales inválidas", text_color="red")
            return

        def mostrar_error(errores):
            self.widgets["mensaje_login"].configure(text="❌ Credenciales incorrectas", text_color="red")

        def on_success(usuario):
            self.widgets["mensaje_login"].configure(text="✅ Bienvenido", text_color="green")
            if self.on_login_success:
                self.on_login_success(usuario)

        self.login_controller.validar_login(
            email=campos["usuario"],
            password=campos["contrasena"],
            recordar=False,
            mostrar_error=mostrar_error,
            on_success=on_success
        )
    #registro de usuario
    def registrar_usuario(self):
        campos = {
            "nombre": self.widgets["nombre"].get(),
            "email": self.widgets["email_registro"].get(),
            "password": self.widgets["password_registro"].get(),
            "confirmar": self.widgets["confirmar_registro"].get()
        }

        validador = ValidadorInteractivo(
            reglas={
                "nombre": Validador.es_solo_letras,
                "email": Validador.es_email_valido,
                "password": Validador.es_contrasena_valida,
                "confirmar": lambda v: v == campos["password"]
            },
            errores={
                "nombre": "Solo letras",
                "email": "Email inválido",
                "password": "Debe tener al menos 6 caracteres, una letra y un número",
                "confirmar": "Las contraseñas no coinciden"
            }
        )

        errores = validador.validar_formulario(campos, widgets=self.widgets)

        if errores:
            return

        def mostrar_error(errores):
            for campo, mensaje in errores.items():
                self.widgets[f"{campo}_registro"].configure(placeholder_text=mensaje)

        def on_success():
            self.mostrar_modo("login")

        self.registro_controller.registrar_usuario(
            nombre=campos["nombre"],
            email=campos["email"],
            password=campos["password"],
            confirmar=campos["confirmar"],
            mostrar_error=mostrar_error,
            on_success=on_success
        )

    #enviar codigo de recuperar o mostrar en pantalla
    def enviar_codigo(self):
        email = self.widgets["email_recuperar"].get().strip()

        if not email:
            self.widgets["mensaje_recuperar"].configure(text="⚠️ Ingresá tu email", text_color="orange")
            return

        def mostrar_mensaje(texto, color):
            self.widgets["mensaje_recuperar"].configure(text=texto, text_color=color)

        exito = self.recuperar_controller.enviar_codigo(
            email=email,
            mostrar_mensaje=mostrar_mensaje
        )

        if exito:
            self.mostrar_modo("cambio")

    #cambiar contrasena
    def actualizar_contrasena(self):
        campos = {
            "email": self.widgets["email_cambio"].get(),
            "token": self.widgets["token_cambio"].get(),
            "nueva": self.widgets["nueva_cambio"].get(),
            "confirmar": self.widgets["confirmar_cambio"].get()
        }

        def mostrar_mensaje(texto, color):
            self.widgets["mensaje_cambio"].configure(text=texto, text_color=color)

        exito = self.cambio_controller.cambiar_contrasena(
            email=campos["email"],
            token=campos["token"],
            nueva=campos["nueva"],
            confirmar=campos["confirmar"],
            mostrar_mensaje=mostrar_mensaje
        )

        if exito:
            self.mostrar_modo("login")


            email = self.widgets["email_cambio"].get()
            token = self.widgets["token_cambio"].get()
            nueva = self.widgets["nueva_cambio"].get()
            confirmar = self.widgets["confirmar_cambio"].get()

            def mostrar_mensaje(texto, color):
                self.widgets["mensaje_cambio"].configure(text=texto, text_color=color)

            
            exito = self.cambio_controller.cambiar_contrasena(
                email=email,
                token=token,
                nueva=nueva,
                confirmar=confirmar,
                mostrar_mensaje=mostrar_mensaje
            )
            if exito:
                self.mostrar_modo("login")

        def limpiar(self):
            for widget in self.contenedor.winfo_children():
                widget.destroy()

