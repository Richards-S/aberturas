from modelos.usuarios import Usuarios
from datetime import datetime
from dao.usuariosDAO import UsuariosDAO

class RegistroController:
    def __init__(self, conexion):
        self.usuario_dao = UsuariosDAO(conexion)

    def registrar_usuario(self, nombre, email, password, confirmar, mostrar_error=None, on_success=None):
        # Validación básica de datos (sin interacción visual)
        if not nombre or not email or not password or not confirmar:
            if mostrar_error:
                mostrar_error({"formulario": "⚠️ Completá todos los campos"})
            return False

        if password != confirmar:
            if mostrar_error:
                mostrar_error({"confirmar": "❌ Las contraseñas no coinciden"})
            return False

        nuevo_usuario = Usuarios(
            Nombre=nombre,
            Email=email,
            PasswordHash=password,
            Rol="Usuario",
            Estado="Activo",
            FechaCreacion=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

        creado = self.usuario_dao.crear(nuevo_usuario)

        if creado:
            if on_success:
                on_success()
            return True
        else:
            if mostrar_error:
                mostrar_error({"email": "❌ Ya existe un usuario con ese email"})
            return False

