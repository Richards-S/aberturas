from dao.base_dao import BaseDAO
from models.ventas import Venta
from database.db_connection import get_connection


class VentaDAO(BaseDAO):
    def __init__(self):
        super().__init__(Venta, "Ventas", "VentaID")

    def insertar(self, venta: Venta):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO Ventas (PresupuestoID, Fecha, Total)
            VALUES (?, ?, ?)
        """,
            (venta.PresupuestoID, venta.Fecha, venta.Total),
        )
        conn.commit()
        conn.close()

    def actualizar(self, venta: Venta):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Ventas SET PresupuestoID = ?, Fecha = ?, Total = ?
            WHERE VentaID = ?
        """,
            (venta.PresupuestoID, venta.Fecha, venta.Total, venta.VentaID),
        )
        conn.commit()
        conn.close()
