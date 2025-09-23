from database.db_connection import get_connection


class BaseDAO:
    def __init__(self, modelo_cls, tabla, id_campo):
        self.modelo_cls = modelo_cls
        self.tabla = tabla
        self.id_campo = id_campo

    def obtener_por_id(self, id_valor):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT * FROM {self.tabla} WHERE {self.id_campo} = ?", (id_valor,)
        )
        row = cursor.fetchone()
        conn.close()
        return self.modelo_cls(**dict(row)) if row else None

    def listar_todos(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(f"SELECT * FROM {self.tabla}")
        rows = cursor.fetchall()
        conn.close()
        return [self.modelo_cls(**dict(row)) for row in rows]

    def eliminar_por_id(self, id_valor):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            f"DELETE FROM {self.tabla} WHERE {self.id_campo} = ?", (id_valor,)
        )
        conn.commit()
        conn.close()
