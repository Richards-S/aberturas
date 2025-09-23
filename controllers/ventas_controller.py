"""
Controlador CRUD para Ventas.
Incluye funciones para crear, leer, actualizar y eliminar ventas, con validaciones y manejo de errores.
"""

from database.db_connection import get_connection
from models.ventas import Venta
import sqlite3


def crear_venta(venta: Venta):
    """Crea una nueva venta en la base de datos."""
    from controllers.detalle_presupuesto_controller import (
        listar_detalles_por_presupuesto,
    )
    from controllers.materiales_controller import (
        obtener_material_por_codigo,
        actualizar_material,
    )
    from controllers.productos_controller import (
        obtener_producto_por_id,
        actualizar_producto,
    )

    detalles = listar_detalles_por_presupuesto(venta.presupuesto_id)
    # Validar stock
    for d in detalles:
        if d["TipoItem"] == "material":
            mat = obtener_material_por_codigo(d["ItemID"])
            if not mat or float(mat["StockActual"]) < float(d["Cantidad"]):
                raise ValueError(f"Stock insuficiente para material {d['ItemID']}")
        elif d["TipoItem"] == "producto":
            prod = obtener_producto_por_id(d["ItemID"])
            if not prod or float(prod["StockActual"]) < float(d["Cantidad"]):
                raise ValueError(f"Stock insuficiente para producto {d['ItemID']}")
    # Descontar stock
    conn = get_connection()
    try:
        with conn:
            for d in detalles:
                if d["TipoItem"] == "material":
                    mat = obtener_material_por_codigo(d["ItemID"])
                    nuevo_stock = float(mat["StockActual"]) - float(d["Cantidad"])
                    actualizar_material(mat["MaterialID"], {"StockActual": nuevo_stock})
                elif d["TipoItem"] == "producto":
                    prod = obtener_producto_por_id(d["ItemID"])
                    nuevo_stock = float(prod["StockActual"]) - float(d["Cantidad"])
                    actualizar_producto(
                        prod["ProductoID"], {"StockActual": nuevo_stock}
                    )
            conn.execute(
                """
				INSERT INTO Ventas (PresupuestoID, Fecha, Total, UsuarioID, Observaciones)
				VALUES (?, ?, ?, ?, ?)
			""",
                (
                    venta.presupuesto_id,
                    venta.fecha,
                    venta.total,
                    venta.usuario_id,
                    venta.observaciones,
                ),
            )
    except sqlite3.IntegrityError as e:
        raise ValueError(f"Error de integridad: {e}")
    finally:
        conn.close()


def obtener_venta_por_id(venta_id):
    """Obtiene una venta por su ID."""
    conn = get_connection()
    venta = None
    try:
        cur = conn.execute("SELECT * FROM Ventas WHERE VentaID = ?", (venta_id,))
        row = cur.fetchone()
        if row:
            venta = dict(zip([col[0] for col in cur.description], row))
    finally:
        conn.close()
    return venta


def listar_ventas():
    """Devuelve una lista de todas las ventas."""
    conn = get_connection()
    ventas = []
    try:
        cur = conn.execute("SELECT * FROM Ventas")
        cols = [col[0] for col in cur.description]
        for row in cur.fetchall():
            ventas.append(dict(zip(cols, row)))
    finally:
        conn.close()
    return ventas


def actualizar_venta(venta_id, datos):
    """Actualiza los datos de una venta por su ID. 'datos' es un dict con los campos a modificar."""
    conn = get_connection()
    try:
        campos = ", ".join([f"{k} = ?" for k in datos.keys()])
        valores = list(datos.values())
        valores.append(venta_id)
        with conn:
            conn.execute(f"UPDATE Ventas SET {campos} WHERE VentaID = ?", valores)
    finally:
        conn.close()


def eliminar_venta(venta_id):
    """Elimina una venta por su ID."""
    conn = get_connection()
    try:
        with conn:
            conn.execute("DELETE FROM Ventas WHERE VentaID = ?", (venta_id,))
    finally:
        conn.close()
