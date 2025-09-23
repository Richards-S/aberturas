from dao.base_dao import BaseDAO
from models.usuarios import Usuario
from database.db_connection import get_connection


class UsuarioDAO(BaseDAO):
    def __init__(self):
        super().__init__(Usuario, "Usuarios", "UsuarioID")

    def insertar(self, usuario: Usuario):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO Usuarios (Nombre, Apellido, Email, Telefono, Rol, Estado,
            PasswordHash, Salt, FechaCreacion, UltimoAcceso, IntentosFallidos, BloqueadoHasta)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
            (
                usuario.Nombre,
                usuario.Apellido,
                usuario.Email,
                usuario.Telefono,
                usuario.Rol,
                usuario.Estado,
                usuario.PasswordHash,
                usuario.Salt,
                usuario.FechaCreacion,
                usuario.UltimoAcceso,
                usuario.IntentosFallidos,
                usuario.BloqueadoHasta,
            ),
        )
        conn.commit()
        conn.close()

    def actualizar(self, usuario: Usuario):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Usuarios SET Nombre = ?, Apellido = ?, Email = ?, Telefono = ?, Rol = ?, Estado = ?,
            PasswordHash = ?, Salt = ?, FechaCreacion = ?, UltimoAcceso = ?, IntentosFallidos = ?, BloqueadoHasta = ?
            WHERE UsuarioID = ?
        """,
            (
                usuario.Nombre,
                usuario.Apellido,
                usuario.Email,
                usuario.Telefono,
                usuario.Rol,
                usuario.Estado,
                usuario.PasswordHash,
                usuario.Salt,
                usuario.FechaCreacion,
                usuario.UltimoAcceso,
                usuario.IntentosFallidos,
                usuario.BloqueadoHasta,
                usuario.UsuarioID,
            ),
        )
        conn.commit()
        conn.close()
