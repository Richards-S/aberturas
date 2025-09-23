"""
Modelo y utilidades para auditoría de acciones de usuario.
"""

import datetime
from database.db_connection import get_connection


def registrar_evento_auditoria(usuario_id, accion, descripcion=None):
    """
    Registra un evento de auditoría en la base de datos.
    :param usuario_id: ID del usuario que realiza la acción
    :param accion: Acción realizada (ej: 'login', 'logout', 'registro', 'reset_password')
    :param descripcion: Descripción adicional (opcional)
    """
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                """
                INSERT INTO Auditoria (UsuarioID, Accion, Descripcion, FechaHora)
                VALUES (?, ?, ?, ?)
            """,
                (usuario_id, accion, descripcion, datetime.datetime.now()),
            )
    finally:
        conn.close()
