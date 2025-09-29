import bcrypt
import sqlite3
from datetime import datetime
from dao.usuarios_dao import UsuariosDAO
from modelos.usuarios import Usuarios
from util.sesion import guardar_sesion
from util.token import generar_token, enviar_token

class Acceso:
    def __init__(self, conexion):
        self.dao = UsuariosDAO(conexion)

    def login(self, email, contrasena, recordar=False):
        usuario = self.dao.buscar_por_email(email)
        if not usuario or usuario.Estado != "Activo":
            return None

        if bcrypt.checkpw(contrasena.encode(), usuario.PasswordHash.encode()):
            self.dao.actualizar_ultimo_acceso(usuario.UsuarioID)
            if recordar:
                guardar_sesion(usuario)
            return usuario
        return None

    def registrar_admin(self, email, contrasena, nombre="", apellido=""):
        salt = bcrypt.gensalt()
        hash = bcrypt.hashpw(contrasena.encode(), salt).decode()

        nuevo = Usuarios(
            Nombre=nombre,
            Apellido=apellido,
            Email=email,
            Telefono="",
            Rol="admin",
            Estado="Activo",
            PasswordHash=hash,
            Salt=salt.decode(),
            FechaCreacion=datetime.now().strftime("%d/%m/%Y %H:%M"),
            UltimoAcceso="",
        )
        return self.dao.crear(nuevo)

    def recuperar_contrasena(self, email):
        usuario = self.dao.buscar_por_email(email)
        if not usuario:
            return False

        token = generar_token()
        self.dao.guardar_token(email, token)
        enviar_token(email, token)
        return True

    def actualizar_contrasena(self, email, token, nueva_contrasena):
        if not self.dao.validar_token(email, token):
            return False

        salt = bcrypt.gensalt()
        hash = bcrypt.hashpw(nueva_contrasena.encode(), salt).decode()
        return self.dao.actualizar_password(email, hash, salt.decode())

