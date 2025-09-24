def resetear_password(email, nueva_password, salt):
    """Resetea la contraseña de un usuario dado su email."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                "UPDATE Usuarios SET PasswordHash = ?, Salt = ?, IntentosFallidos = 0, BloqueadoHasta = NULL WHERE Email = ?",
                (nueva_password, salt, email),
            )
    finally:
        conn.close()


"""
Controlador CRUD para Usuarios.
Incluye funciones para crear, leer, actualizar y eliminar usuarios, con validaciones y manejo de errores.
"""
from database.db_connection import get_connection
from models.usuarios import Usuario
import sqlite3


def crear_usuario(usuario: Usuario):
    """Crea un nuevo usuario en la base de datos."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                """
				INSERT INTO Usuarios (Nombre, Apellido, Email, Telefono, Rol, Estado, PasswordHash, Salt, FechaCreacion, UltimoAcceso, IntentosFallidos, BloqueadoHasta)
				VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
			""",
                (
                    usuario.nombre,
                    usuario.apellido,
                    usuario.email,
                    usuario.telefono,
                    usuario.rol,
                    usuario.estado,
                    usuario.password_hash,
                    usuario.salt,
                    usuario.fecha_creacion,
                    usuario.ultimo_acceso,
                    usuario.intentos_fallidos,
                    usuario.bloqueado_hasta,
                ),
            )
    except sqlite3.IntegrityError as e:
        raise ValueError(f"Error de integridad: {e}")
    finally:
        conn.close()


def obtener_usuario_por_email(email):
    """Obtiene un usuario por su email."""
    conn = get_connection()
    usuario = None
    try:
        cur = conn.execute("SELECT * FROM Usuarios WHERE Email = ?", (email,))
        row = cur.fetchone()
        if row:
            usuario = dict(zip([col[0] for col in cur.description], row))
    finally:
        conn.close()
    return usuario


def listar_usuarios():
    """Devuelve una lista de todos los usuarios."""
    conn = get_connection()
    usuarios = []
    try:
        cur = conn.execute("SELECT * FROM Usuarios")
        cols = [col[0] for col in cur.description]
        for row in cur.fetchall():
            usuarios.append(dict(zip(cols, row)))
    finally:
        conn.close()
    return usuarios


def actualizar_usuario(usuario_id, datos):
    """Actualiza los datos de un usuario por su ID. 'datos' es un dict con los campos a modificar."""
    conn = get_connection()
    try:
        campos = ", ".join([f"{k} = ?" for k in datos.keys()])
        valores = list(datos.values())
        valores.append(usuario_id)
        with conn:
            conn.execute(f"UPDATE Usuarios SET {campos} WHERE UsuarioID = ?", valores)
    finally:
        conn.close()


def eliminar_usuario(usuario_id):
    """Elimina un usuario por su ID."""
    conn = get_connection()
    try:
        with conn:
            conn.execute("DELETE FROM Usuarios WHERE UsuarioID = ?", (usuario_id,))
    finally:
        conn.close()
