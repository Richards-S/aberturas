"""
Controlador CRUD para DetallePresupuesto.
Permite agregar, listar y eliminar ítems de un presupuesto.
"""

from database.db_connection import get_connection
from models.detalle_presupuesto import DetallePresupuesto
import sqlite3


def agregar_detalle(detalle: DetallePresupuesto):
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                """
                INSERT INTO DetallePresupuesto (PresupuestoID, TipoItem, ItemID, Cantidad, PrecioUnitario, Subtotal)
                VALUES (?, ?, ?, ?, ?, ?)
            """,
                (
                    detalle.presupuesto_id,
                    detalle.tipo_item,
                    detalle.item_id,
                    detalle.cantidad,
                    detalle.precio_unitario,
                    detalle.subtotal,
                ),
            )
    except sqlite3.IntegrityError as e:
        raise ValueError(f"Error de integridad: {e}")
    finally:
        conn.close()


def listar_detalles_por_presupuesto(presupuesto_id):
    conn = get_connection()
    detalles = []
    try:
        cur = conn.execute(
            "SELECT * FROM DetallePresupuesto WHERE PresupuestoID = ?",
            (presupuesto_id,),
        )
        cols = [col[0] for col in cur.description]
        for row in cur.fetchall():
            detalles.append(dict(zip(cols, row)))
    finally:
        conn.close()
    return detalles


def eliminar_detalle(detalle_id):
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                "DELETE FROM DetallePresupuesto WHERE DetalleID = ?", (detalle_id,)
            )
    finally:
        conn.close()
