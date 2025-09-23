from dao.base_dao import BaseDAO
from models.materiales import Material
from database.db_connection import get_connection


class MaterialDAO(BaseDAO):
    def __init__(self):
        super().__init__(Material, "Materiales", "MaterialID")

    def insertar(self, material: Material):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO Materiales (CodigoMaterial, Nombre, ProveedorID, Precio, Estado)
            VALUES (?, ?, ?, ?, ?)
        """,
            (
                material.CodigoMaterial,
                material.Nombre,
                material.ProveedorID,
                material.Precio,
                material.Estado,
            ),
        )
        conn.commit()
        conn.close()

    def actualizar(self, material: Material):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Materiales SET CodigoMaterial = ?, Nombre = ?, ProveedorID = ?, Precio = ?, Estado = ?
            WHERE MaterialID = ?
        """,
            (
                material.CodigoMaterial,
                material.Nombre,
                material.ProveedorID,
                material.Precio,
                material.Estado,
                material.MaterialID,
            ),
        )
        conn.commit()
        conn.close()
