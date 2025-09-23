from dao.base_dao import BaseDAO
from models.presupuestos import Presupuesto
from database.db_connection import get_connection


class PresupuestoDAO(BaseDAO):
    def __init__(self):
        super().__init__(Presupuesto, "Presupuestos", "PresupuestoID")

    def insertar(self, presupuesto: Presupuesto):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO Presupuestos (ClienteID, Estado, TotalEstimado, FechaCreacion)
            VALUES (?, ?, ?, ?)
        """,
            (
                presupuesto.ClienteID,
                presupuesto.Estado,
                presupuesto.TotalEstimado,
                presupuesto.FechaCreacion,
            ),
        )
        conn.commit()
        conn.close()

    def actualizar(self, presupuesto: Presupuesto):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Presupuestos SET ClienteID = ?, Estado = ?, TotalEstimado = ?, FechaCreacion = ?
            WHERE PresupuestoID = ?
        """,
            (
                presupuesto.ClienteID,
                presupuesto.Estado,
                presupuesto.TotalEstimado,
                presupuesto.FechaCreacion,
                presupuesto.PresupuestoID,
            ),
        )
        conn.commit()
        conn.close()
