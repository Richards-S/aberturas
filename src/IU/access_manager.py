from gestion_acceso.acceso import Acceso
from config.tema_config import aplicar_config_personalizada
from vista_base import aplicar_estilos_a_formulario
from utils.sesion import cargar_sesion, guardar_sesion
from IU.vista_manager import VistaManager
from dao.usuariosDAO import UsuariosDAO

class AccessManager:
    def __init__(self, master, conexion, on_login_success):
        self.on_login_success = on_login_success
        self.master = master
        self.conexion = conexion
        self.verificar_sesion()

        # 🔧 Instanciar VistaManager con tema aplicado
        self.vista = VistaManager(
            contenedor=master,
            conexion=conexion,
            aplicar_tema=aplicar_tema
        )

        # ✅ Asignar callbacks después de instanciar
        self.vista.on_login_success = self._login_exitoso
        self.vista.abrir_registro = self.mostrar_registro
        self.vista.recuperar_contrasena = self.mostrar_recuperacion
        self.vista.volver_login = self.mostrar_login

        # 🔐 Lógica de acceso
        self.acceso = Acceso(conexion)
        self.usuario_dao = UsuariosDAO(conexion)
    
    def _login_exitoso(self, usuario):
        guardar_sesion(usuario)
        self.on_login_success(usuario)

    def mostrar_registro(self):
        self.vista.mostrar_modo("registro")

    def mostrar_recuperacion(self):
        self.vista.mostrar_modo("recuperar")

    def mostrar_login(self):
        self.vista.mostrar_modo("login")
    
    def verificar_sesion(self):
        email = cargar_sesion()
        if email:
            usuario = self.usuario_dao.buscar_por_email(email)
            if usuario and getattr(usuario, "Estado", None) == "Activo":
                self._login_exitoso(usuario)

def aplicar_tema(widget):
    aplicar_config_personalizada(widget)
    aplicar_estilos_a_formulario(widget)



