from dao.usuariosDAO import UsuariosDAO
from gestion_acceso.acceso import Acceso

class LoginController:
    def __init__(self, conexion):
        self.usuario_dao = UsuariosDAO(conexion)
        self.acceso = Acceso(conexion)

    def validar_login(self, email, password, recordar=False, mostrar_error=None, on_success=None):
        if not email or not password:
            if mostrar_error:
                mostrar_error({"formulario": "⚠️ Completá todos los campos"})
            return False

        usuario = self.usuario_dao.validar_credenciales(email, password)

        if usuario:
            if recordar:
                with open("sesion.ini", "w") as f:
                    f.write(f"{usuario.Email}|{usuario.Rol}")
            if on_success:
                on_success(usuario)
            return True
        else:
            if mostrar_error:
                mostrar_error({"contrasena": "❌ Credenciales incorrectas"})
            return False

