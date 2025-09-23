"""
Controlador CRUD para Productos Terminados.
Incluye funciones para crear, leer, actualizar y eliminar productos, con validaciones y manejo de errores.
"""

from database.db_connection import get_connection
from models.productos import ProductoTerminado
import sqlite3


def crear_producto(producto: ProductoTerminado):
    """Crea un nuevo producto terminado en la base de datos."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                """
				INSERT INTO ProductosTerminados (Nombre, Tipo, Alto, Ancho, Espesor, CostoProduccion, PrecioVenta, StockActual, Linea, Estado)
				VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
			""",
                (
                    producto.nombre,
                    producto.tipo,
                    producto.alto,
                    producto.ancho,
                    producto.espesor,
                    producto.costo_produccion,
                    producto.precio_venta,
                    producto.stock_actual,
                    producto.linea,
                    producto.estado,
                ),
            )
    except sqlite3.IntegrityError as e:
        raise ValueError(f"Error de integridad: {e}")
    finally:
        conn.close()


def obtener_producto_por_id(producto_id):
    """Obtiene un producto terminado por su ID."""
    conn = get_connection()
    producto = None
    try:
        cur = conn.execute(
            "SELECT * FROM ProductosTerminados WHERE ProductoID = ?", (producto_id,)
        )
        row = cur.fetchone()
        if row:
            producto = dict(zip([col[0] for col in cur.description], row))
    finally:
        conn.close()
    return producto


def listar_productos():
    """Devuelve una lista de todos los productos terminados."""
    conn = get_connection()
    productos = []
    try:
        cur = conn.execute("SELECT * FROM ProductosTerminados")
        cols = [col[0] for col in cur.description]
        for row in cur.fetchall():
            productos.append(dict(zip(cols, row)))
    finally:
        conn.close()
    return productos


def actualizar_producto(producto_id, datos):
    """Actualiza los datos de un producto terminado por su ID. 'datos' es un dict con los campos a modificar."""
    conn = get_connection()
    try:
        campos = ", ".join([f"{k} = ?" for k in datos.keys()])
        valores = list(datos.values())
        valores.append(producto_id)
        with conn:
            conn.execute(
                f"UPDATE ProductosTerminados SET {campos} WHERE ProductoID = ?", valores
            )
    finally:
        conn.close()


def eliminar_producto(producto_id):
    """Elimina un producto terminado por su ID."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                "DELETE FROM ProductosTerminados WHERE ProductoID = ?", (producto_id,)
            )
    finally:
        conn.close()
