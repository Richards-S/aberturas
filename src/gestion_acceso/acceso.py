import bcrypt
from datetime import datetime
from dao.usuariosDAO import UsuariosDAO
from modelos.usuarios import Usuarios
from utils.token import generar_token, enviar_token
from utils.generar_hash_y_salt import generar_hash_y_salt

class Acceso:
    def __init__(self, conexion):
        self.usuarioDAO = UsuariosDAO(conexion)

    def registrar_admin(self, email, contrasena, nombre="", apellido=""):
        hash, salt = generar_hash_y_salt(contrasena)

        nuevo = Usuarios(
            Nombre=nombre,
            Apellido=apellido,
            Email=email,
            Telefono="",
            Rol="admin",
            Estado="Activo",
            PasswordHash=hash,
            Salt=salt,
            FechaCreacion=datetime.now().strftime("%d/%m/%Y %H:%M"),
            UltimoAcceso="",
        )
        return self.usuarioDAO.insertar(nuevo)

    def recuperar_contrasena(self, email):
        usuario = self.usuarioDAO.buscar_por_email(email)
        if not usuario:
            return False

        token = generar_token()
        self.usuarioDAO.guardar_token(email, token)
        enviar_token(email, token)
        return True

    def actualizar_contrasena(self, email, token, nueva_contrasena):
        if not self.usuarioDAO.validar_token(email, token):
            return False

        salt = bcrypt.gensalt()
        hash = bcrypt.hashpw(nueva_contrasena.encode(), salt).decode()
        return self.usuarioDAO.actualizar_password(email, hash, salt.decode())
    
    def validar_credenciales(self, email, contrasena):
        return self.usuarioDAO.validar_credenciales(email, contrasena)



