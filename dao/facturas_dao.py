from database.db_connection import get_connection
from models.facturas import Factura


class FacturaDAO:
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

    def obtener_por_id(self, factura_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Facturas WHERE FacturaID = ?", (factura_id,))
        row = cursor.fetchone()
        conn.close()
        return Factura(**dict(row)) if row else None

    def listar_todos(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Facturas")
        rows = cursor.fetchall()
        conn.close()
        return [Factura(**dict(row)) for row in rows]

    def eliminar_por_id(self, factura_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Facturas WHERE FacturaID = ?", (factura_id,))
        conn.commit()
        conn.close()

    def actualizar(self, factura: Factura):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Facturas
            SET VentaID = ?, EstadoPago = ?, MontoTotal = ?, FechaEmision = ?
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
