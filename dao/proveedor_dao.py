from dao.base_dao import BaseDAO
from models.proveedores import Proveedor
from database.db_connection import get_connection


class ProveedorDAO(BaseDAO):
    def __init__(self):
        super().__init__(Proveedor, "Proveedores", "ProveedorID")

    def insertar(self, proveedor: Proveedor):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO Proveedores (Nombre, Telefono, Email, Estado)
            VALUES (?, ?, ?, ?)
        """,
            (proveedor.Nombre, proveedor.Telefono, proveedor.Email, proveedor.Estado),
        )
        conn.commit()
        conn.close()

    def actualizar(self, proveedor: Proveedor):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Proveedores SET Nombre = ?, Telefono = ?, Email = ?, Estado = ?
            WHERE ProveedorID = ?
        """,
            (
                proveedor.Nombre,
                proveedor.Telefono,
                proveedor.Email,
                proveedor.Estado,
                proveedor.ProveedorID,
            ),
        )
        conn.commit()
        conn.close()
