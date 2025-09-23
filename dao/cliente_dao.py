from database.db_connection import get_connection
from models.clientes import Cliente


class ClienteDAO:
    def insertar(self, cliente: Cliente):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO Clientes (Nombre, CUIT_DNI, Estado, FechaAlta)
            VALUES (?, ?, ?, ?)
        """,
            (cliente.Nombre, cliente.CUIT_DNI, cliente.Estado, cliente.FechaAlta),
        )
        conn.commit()
        conn.close()

    def obtener_por_id(self, cliente_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Clientes WHERE ClienteID = ?", (cliente_id,))
        row = cursor.fetchone()
        conn.close()
        return Cliente(**dict(row)) if row else None

    def listar_todos(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Clientes")
        rows = cursor.fetchall()
        conn.close()
        return [Cliente(**dict(row)) for row in rows]

    def eliminar_por_id(self, cliente_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM Clientes WHERE ClienteID = ?", (cliente_id,))
        conn.commit()
        conn.close()

    def actualizar(self, cliente: Cliente):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE Clientes
            SET Nombre = ?, CUIT_DNI = ?, Estado = ?, FechaAlta = ?
            WHERE ClienteID = ?
        """,
            (
                cliente.Nombre,
                cliente.CUIT_DNI,
                cliente.Estado,
                cliente.FechaAlta,
                cliente.ClienteID,
            ),
        )
        conn.commit()
        conn.close()
