"""
Controlador CRUD para Proveedores.
Incluye funciones para crear, leer, actualizar y eliminar proveedores, con validaciones y manejo de errores.
"""

from database.db_connection import get_connection
from models.proveedores import Proveedor
import sqlite3


def crear_proveedor(proveedor: Proveedor):
    """Crea un nuevo proveedor en la base de datos."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                """
				INSERT INTO Proveedores (Nombre, CUIT, Direccion, Telefono, Email, Estado)
				VALUES (?, ?, ?, ?, ?, ?)
			""",
                (
                    proveedor.nombre,
                    proveedor.cuit,
                    proveedor.direccion,
                    proveedor.telefono,
                    proveedor.email,
                    proveedor.estado,
                ),
            )
    except sqlite3.IntegrityError as e:
        raise ValueError(f"Error de integridad: {e}")
    finally:
        conn.close()


def obtener_proveedor_por_id(proveedor_id):
    """Obtiene un proveedor por su ID."""
    conn = get_connection()
    proveedor = None
    try:
        cur = conn.execute(
            "SELECT * FROM Proveedores WHERE ProveedorID = ?", (proveedor_id,)
        )
        row = cur.fetchone()
        if row:
            proveedor = dict(zip([col[0] for col in cur.description], row))
    finally:
        conn.close()
    return proveedor


def listar_proveedores():
    """Devuelve una lista de todos los proveedores."""
    conn = get_connection()
    proveedores = []
    try:
        cur = conn.execute("SELECT * FROM Proveedores")
        cols = [col[0] for col in cur.description]
        for row in cur.fetchall():
            proveedores.append(dict(zip(cols, row)))
    finally:
        conn.close()
    return proveedores


def actualizar_proveedor(proveedor_id, datos):
    """Actualiza los datos de un proveedor por su ID. 'datos' es un dict con los campos a modificar."""
    conn = get_connection()
    try:
        campos = ", ".join([f"{k} = ?" for k in datos.keys()])
        valores = list(datos.values())
        valores.append(proveedor_id)
        with conn:
            conn.execute(
                f"UPDATE Proveedores SET {campos} WHERE ProveedorID = ?", valores
            )
    finally:
        conn.close()


def eliminar_proveedor(proveedor_id):
    """Elimina un proveedor por su ID."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                "DELETE FROM Proveedores WHERE ProveedorID = ?", (proveedor_id,)
            )
    finally:
        conn.close()
