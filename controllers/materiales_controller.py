"""
Controlador CRUD para Materiales.
Incluye funciones para crear, leer, actualizar y eliminar materiales, con validaciones y manejo de errores.
"""

from database.db_connection import get_connection
from models.materiales import Material
import sqlite3


def crear_material(material: Material):
    """Crea un nuevo material en la base de datos."""
    conn = get_connection()
    try:
        with conn:
            conn.execute(
                """
				INSERT INTO Materiales (CodigoMaterial, Nombre, Descripcion, UnidadMedida, StockActual, StockMinimo, PrecioActual, ProveedorID, ImagenPerfil, Estado)
				VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
			""",
                (
                    material.codigo,
                    material.nombre,
                    material.descripcion,
                    material.unidad_medida,
                    material.stock_actual,
                    material.stock_minimo,
                    material.precio_actual,
                    material.proveedor_id,
                    material.imagen_perfil,
                    material.estado,
                ),
            )
    except sqlite3.IntegrityError as e:
        raise ValueError(f"Error de integridad: {e}")
    finally:
        conn.close()


def obtener_material_por_codigo(codigo):
    """Obtiene un material por su código alfanumérico."""
    conn = get_connection()
    material = None
    try:
        cur = conn.execute(
            "SELECT * FROM Materiales WHERE CodigoMaterial = ?", (codigo,)
        )
        row = cur.fetchone()
        if row:
            material = dict(zip([col[0] for col in cur.description], row))
    finally:
        conn.close()
    return material


def listar_materiales():
    """Devuelve una lista de todos los materiales."""
    conn = get_connection()
    materiales = []
    try:
        cur = conn.execute("SELECT * FROM Materiales")
        cols = [col[0] for col in cur.description]
        for row in cur.fetchall():
            materiales.append(dict(zip(cols, row)))
    finally:
        conn.close()
    return materiales


def actualizar_material(material_id, datos):
    """Actualiza los datos de un material por su ID. 'datos' es un dict con los campos a modificar."""
    conn = get_connection()
    try:
        campos = ", ".join([f"{k} = ?" for k in datos.keys()])
        valores = list(datos.values())
        valores.append(material_id)
        with conn:
            conn.execute(
                f"UPDATE Materiales SET {campos} WHERE MaterialID = ?", valores
            )
    finally:
        conn.close()


def eliminar_material(material_id):
    """Elimina un material por su ID."""
    conn = get_connection()
    try:
        with conn:
            conn.execute("DELETE FROM Materiales WHERE MaterialID = ?", (material_id,))
    finally:
        conn.close()
