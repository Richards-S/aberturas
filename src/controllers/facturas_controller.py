"""
Controlador CRUD para Facturas.
Incluye funciones para crear, leer, actualizar y eliminar facturas, con validaciones y manejo de errores.
"""

from database.db_connection import get_connection
from models.facturas import Factura
import sqlite3


def crear_factura(factura: Factura):
    """Crea una nueva factura en la base de datos."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                """
				INSERT INTO Facturas (VentaID, ClienteID, FechaEmision, FechaVencimiento, MontoTotal, EstadoPago, MetodoPago, Observaciones)
				VALUES (?, ?, ?, ?, ?, ?, ?, ?)
			""",
                (
                    factura.venta_id,
                    factura.cliente_id,
                    factura.fecha_emision,
                    factura.fecha_vencimiento,
                    factura.monto_total,
                    factura.estado_pago,
                    factura.metodo_pago,
                    factura.observaciones,
                ),
            )
    except sqlite3.IntegrityError as e:
        raise ValueError(f"Error de integridad: {e}")
    finally:
        conn.close()


def obtener_factura_por_id(factura_id):
    """Obtiene una factura por su ID."""
    conn = get_connection()
    factura = None
    try:
        cur = conn.execute("SELECT * FROM Facturas WHERE FacturaID = ?", (factura_id,))
        row = cur.fetchone()
        if row:
            factura = dict(zip([col[0] for col in cur.description], row))
    finally:
        conn.close()
    return factura


def listar_facturas():
    """Devuelve una lista de todas las facturas."""
    conn = get_connection()
    facturas = []
    try:
        cur = conn.execute("SELECT * FROM Facturas")
        cols = [col[0] for col in cur.description]
        for row in cur.fetchall():
            facturas.append(dict(zip(cols, row)))
    finally:
        conn.close()
    return facturas


def actualizar_factura(factura_id, datos):
    """Actualiza los datos de una factura por su ID. 'datos' es un dict con los campos a modificar."""
    conn = get_connection()
    try:
        campos = ", ".join([f"{k} = ?" for k in datos.keys()])
        valores = list(datos.values())
        valores.append(factura_id)
        with conn:
            conn.execute(f"UPDATE Facturas SET {campos} WHERE FacturaID = ?", valores)
    finally:
        conn.close()


def eliminar_factura(factura_id):
    """Elimina una factura por su ID."""
    conn = get_connection()
    try:
        with conn:
            conn.execute("DELETE FROM Facturas WHERE FacturaID = ?", (factura_id,))
    finally:
        conn.close()
