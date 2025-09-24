"""
Controlador CRUD para Presupuestos.
Incluye funciones para crear, leer, actualizar y eliminar presupuestos, con validaciones y manejo de errores.
"""

from database.db_connection import get_connection
from models.presupuestos import Presupuesto
import sqlite3


def crear_presupuesto(presupuesto: Presupuesto):
    """Crea un nuevo presupuesto en la base de datos."""
    conn = get_connection()
    try:
        # Calcular total estimado automáticamente si hay ítems
        from models.presupuestos import Presupuesto as PresupuestoModel

        total = PresupuestoModel.calcular_total(
            presupuesto.cliente_id
        )  # cliente_id es presupuesto_id tras guardar ítems
        with conn:
            conn.execute(
                """
				INSERT INTO Presupuestos (ClienteID, UsuarioID, FechaCreacion, FechaVencimiento, Estado, TotalEstimado, Observaciones)
				VALUES (?, ?, ?, ?, ?, ?, ?)
			""",
                (
                    presupuesto.cliente_id,
                    presupuesto.usuario_id,
                    presupuesto.fecha_creacion,
                    presupuesto.fecha_vencimiento,
                    presupuesto.estado,
                    total,
                    presupuesto.observaciones,
                ),
            )
    except sqlite3.IntegrityError as e:
        raise ValueError(f"Error de integridad: {e}")
    finally:
        conn.close()


def obtener_presupuesto_por_id(presupuesto_id):
    """Obtiene un presupuesto por su ID."""
    conn = get_connection()
    presupuesto = None
    try:
        cur = conn.execute(
            "SELECT * FROM Presupuestos WHERE PresupuestoID = ?", (presupuesto_id,)
        )
        row = cur.fetchone()
        if row:
            presupuesto = dict(zip([col[0] for col in cur.description], row))
    finally:
        conn.close()
    return presupuesto


def listar_presupuestos():
    """Devuelve una lista de todos los presupuestos."""
    conn = get_connection()
    presupuestos = []
    try:
        cur = conn.execute("SELECT * FROM Presupuestos")
        cols = [col[0] for col in cur.description]
        for row in cur.fetchall():
            presupuestos.append(dict(zip(cols, row)))
    finally:
        conn.close()
    return presupuestos


def actualizar_presupuesto(presupuesto_id, datos):
    """Actualiza los datos de un presupuesto por su ID. 'datos' es un dict con los campos a modificar."""
    conn = get_connection()
    try:
        campos = ", ".join([f"{k} = ?" for k in datos.keys()])
        valores = list(datos.values())
        valores.append(presupuesto_id)
        with conn:
            conn.execute(
                f"UPDATE Presupuestos SET {campos} WHERE PresupuestoID = ?", valores
            )
    finally:
        conn.close()


def eliminar_presupuesto(presupuesto_id):
    """Elimina un presupuesto por su ID."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                "DELETE FROM Presupuestos WHERE PresupuestoID = ?", (presupuesto_id,)
            )
    finally:
        conn.close()
