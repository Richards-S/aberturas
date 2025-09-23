from database.db_connection import get_connection
from models.detalle_presupuesto import DetallePresupuesto


class DetallePresupuestoDAO:
    def insertar(self, detalle: DetallePresupuesto):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO DetallePresupuesto (
                PresupuestoID, TipoItem, ItemID, Cantidad, PrecioUnitario, Subtotal
            ) VALUES (?, ?, ?, ?, ?, ?)
        """,
            (
                detalle.PresupuestoID,
                detalle.TipoItem,
                detalle.ItemID,
                detalle.Cantidad,
                detalle.PrecioUnitario,
                detalle.Subtotal,
            ),
        )
        conn.commit()
        conn.close()

    def obtener_por_id(self, detalle_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM DetallePresupuesto WHERE DetalleID = ?", (detalle_id,)
        )
        row = cursor.fetchone()
        conn.close()
        return DetallePresupuesto(**dict(row)) if row else None

    def listar_todos(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM DetallePresupuesto")
        rows = cursor.fetchall()
        conn.close()
        return [DetallePresupuesto(**dict(row)) for row in rows]

    def eliminar_por_id(self, detalle_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM DetallePresupuesto WHERE DetalleID = ?", (detalle_id,)
        )
        conn.commit()
        conn.close()

    def actualizar(self, detalle: DetallePresupuesto):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE DetallePresupuesto
            SET PresupuestoID = ?, TipoItem = ?, ItemID = ?, Cantidad = ?, PrecioUnitario = ?, Subtotal = ?
            WHERE DetalleID = ?
        """,
            (
                detalle.PresupuestoID,
                detalle.TipoItem,
                detalle.ItemID,
                detalle.Cantidad,
                detalle.PrecioUnitario,
                detalle.Subtotal,
                detalle.DetalleID,
            ),
        )
        conn.commit()
        conn.close()
