from dao.base_dao import BaseDAO
from models.auditoria import Auditoria
from database.db_connection import get_connection


class AuditoriaDAO(BaseDAO):
    def __init__(self):
        super().__init__(Auditoria, "Auditoria", "AuditoriaID")

    def insertar(self, auditoria: Auditoria):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO Auditoria (UsuarioID, Accion, Descripcion, FechaHora)
            VALUES (?, ?, ?, ?)
        """,
            (
                auditoria.UsuarioID,
                auditoria.Accion,
                auditoria.Descripcion,
                auditoria.FechaHora,
            ),
        )
        conn.commit()
        conn.close()

    def actualizar(self, auditoria: Auditoria):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Auditoria SET UsuarioID = ?, Accion = ?, Descripcion = ?, FechaHora = ?
            WHERE AuditoriaID = ?
        """,
            (
                auditoria.UsuarioID,
                auditoria.Accion,
                auditoria.Descripcion,
                auditoria.FechaHora,
                auditoria.AuditoriaID,
            ),
        )
        conn.commit()
        conn.close()
