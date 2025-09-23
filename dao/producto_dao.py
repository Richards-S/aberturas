from dao.base_dao import BaseDAO
from models.productos import ProductoTerminado
from database.db_connection import get_connection


class ProductoTerminadoDAO(BaseDAO):
    def __init__(self):
        super().__init__(ProductoTerminado, "ProductosTerminados", "ProductoID")

    def insertar(self, producto: ProductoTerminado):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO ProductosTerminados (Nombre, Alto, Ancho, Precio, Estado)
            VALUES (?, ?, ?, ?, ?)
        """,
            (
                producto.Nombre,
                producto.Alto,
                producto.Ancho,
                producto.Precio,
                producto.Estado,
            ),
        )
        conn.commit()
        conn.close()

    def actualizar(self, producto: ProductoTerminado):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE ProductosTerminados SET Nombre = ?, Alto = ?, Ancho = ?, Precio = ?, Estado = ?
            WHERE ProductoID = ?
        """,
            (
                producto.Nombre,
                producto.Alto,
                producto.Ancho,
                producto.Precio,
                producto.Estado,
                producto.ProductoID,
            ),
        )
        conn.commit()
        conn.close()
