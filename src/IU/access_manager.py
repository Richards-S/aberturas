from config.tema_config import aplicar_config_personalizada
from vista_base import aplicar_estilos_a_formulario
from theme_manager import ThemeManager
from IU.login_view import LoginView 
from IU.recuperar_contrasena_view import RecuperarContrasenaView
from IU.cambiar_contrasena_view import CambiarContrasenaView
from IU.form_usuarios import FormUsuarios
from dao.usuariosDAO import UsuariosDAO
from IU.vista_manager import VistaManager

class AccessManager:
    def __init__(self, master, conexion, on_login_success):
        self.master = master
        self.conexion = conexion
        self.on_login_success = on_login_success

        # 🔧 Restauramos la inicialización del VistaManager
        self.vistas = VistaManager(master, aplicar_tema=self.aplicar_tema_y_registrar)
        print("VistaManager inicializado:", isinstance(self.vistas, VistaManager))

        # 🔐 Lógica de acceso
        from gestion_acceso.acceso import Acceso
        self.acceso = Acceso(conexion)
        self.usuario_dao = UsuariosDAO(conexion)

        # 🔍 Verificamos sesión activa
        self.verificar_sesion()

    def aplicar_tema_y_registrar(self, vista):
        aplicar_config_personalizada(vista)
        aplicar_estilos_a_formulario(vista)
        ThemeManager.registrar_vista(vista)

    def verificar_sesion(self):
        from utils.sesion import cargar_sesion
        email_recordado = cargar_sesion()
        if email_recordado:
            usuario = self.usuario_dao.buscar_por_email(email_recordado)
            if usuario and usuario.Estado == "Activo":
                self.on_login_success(usuario, self.master)
                return
        self.mostrar_login()

    def login(self, email, contrasena, recordar=False):
        usuario = self.usuario_dao.buscar_por_email(email)
        if not usuario or usuario.Estado != "Activo":
            return None
        from gestion_acceso.seguridad import validar_contrasena
        if validar_contrasena(contrasena, usuario.PasswordHash):
            if usuario.UsuarioID is not None:
                self.usuario_dao.actualizar_ultimo_acceso(usuario.UsuarioID)
            else:
                print("⚠️ UsuarioID no asignado, no se puede registrar acceso")

            if recordar:
                from utils.sesion import guardar_sesion
                guardar_sesion(usuario)

            return usuario

        return None

    def mostrar_login(self):
        self.vistas.mostrar(LoginView, self.conexion, lambda u: self.on_login_success(u, self.master))
        if self.vistas.vista_actual:
            self.vistas.vista_actual.recuperar_contrasena = self.mostrar_recuperacion
            self.vistas.vista_actual.abrir_registro = self.mostrar_registro

    def mostrar_recuperacion(self):
        self.vistas.mostrar(RecuperarContrasenaView, self.conexion, self)
        if self.vistas.vista_actual:
            self.vistas.vista_actual.volver_login = self.mostrar_login

    def mostrar_cambio_contrasena(self):
        self.vistas.mostrar(CambiarContrasenaView, self.conexion)
        if self.vistas.vista_actual:
            self.vistas.vista_actual.volver_login = self.mostrar_login

    def mostrar_registro(self):
        self.vistas.mostrar(FormUsuarios, self.conexion, self)
        if self.vistas.vista_actual:
            self.vistas.vista_actual.volver_login = self.mostrar_login

    def cerrar_sesion(self):
        with open("sesion.ini", "w") as f:
            f.write("")
        self.mostrar_login()

