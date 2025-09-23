from dao.base_dao import BaseDAO
from models.facturas import Factura
from database.db_connection import get_connection


class FacturaDAO(BaseDAO):
    def __init__(self):
        super().__init__(Factura, "Facturas", "FacturaID")

    def insertar(self, factura: Factura):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO Facturas (VentaID, EstadoPago, MontoTotal, FechaEmision)
            VALUES (?, ?, ?, ?)
        """,
            (
                factura.VentaID,
                factura.EstadoPago,
                factura.MontoTotal,
                factura.FechaEmision,
            ),
        )
        conn.commit()
        conn.close()

    def actualizar(self, factura: Factura):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Facturas SET VentaID = ?, EstadoPago = ?, MontoTotal = ?, FechaEmision = ?
            WHERE FacturaID = ?
        """,
            (
                factura.VentaID,
                factura.EstadoPago,
                factura.MontoTotal,
                factura.FechaEmision,
                factura.FacturaID,
            ),
        )
        conn.commit()
        conn.close()
