"""
Controlador CRUD para Clientes.
Incluye funciones para crear, leer, actualizar y eliminar clientes, con validaciones y manejo de errores.
"""

from database.db_connection import get_connection
from models.clientes import Cliente
import sqlite3


def crear_cliente(cliente: Cliente):
    """Crea un nuevo cliente en la base de datos."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                """
				INSERT INTO Clientes (Nombre, CUIT_DNI, Direccion, Telefono, Email, FechaAlta, Estado)
				VALUES (?, ?, ?, ?, ?, ?, ?)
			""",
                (
                    cliente.nombre,
                    cliente.cuit_dni,
                    cliente.direccion,
                    cliente.telefono,
                    cliente.email,
                    cliente.fecha_alta,
                    cliente.estado,
                ),
            )
    except sqlite3.IntegrityError as e:
        raise ValueError(f"Error de integridad: {e}")
    finally:
        conn.close()


def obtener_cliente_por_id(cliente_id):
    """Obtiene un cliente por su ID."""
    conn = get_connection()
    cliente = None
    try:
        cur = conn.execute("SELECT * FROM Clientes WHERE ClienteID = ?", (cliente_id,))
        row = cur.fetchone()
        if row:
            cliente = dict(zip([col[0] for col in cur.description], row))
    finally:
        conn.close()
    return cliente


def listar_clientes():
    """Devuelve una lista de todos los clientes."""
    conn = get_connection()
    clientes = []
    try:
        cur = conn.execute("SELECT * FROM Clientes")
        cols = [col[0] for col in cur.description]
        for row in cur.fetchall():
            clientes.append(dict(zip(cols, row)))
    finally:
        conn.close()
    return clientes


def actualizar_cliente(cliente_id, datos):
    """Actualiza los datos de un cliente por su ID. 'datos' es un dict con los campos a modificar."""
    conn = get_connection()
    try:
        campos = ", ".join([f"{k} = ?" for k in datos.keys()])
        valores = list(datos.values())
        valores.append(cliente_id)
        with conn:
            conn.execute(f"UPDATE Clientes SET {campos} WHERE ClienteID = ?", valores)
    finally:
        conn.close()


def eliminar_cliente(cliente_id):
    """Elimina un cliente por su ID."""
    conn = get_connection()
    try:
        with conn:
            conn.execute("DELETE FROM Clientes WHERE ClienteID = ?", (cliente_id,))
    finally:
        conn.close()
