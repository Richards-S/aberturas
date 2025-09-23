from database.db_connection import get_connection


def crear_tabla_detalle_presupuesto():
    sql = """
    CREATE TABLE IF NOT EXISTS DetallePresupuesto (
        DetalleID INTEGER PRIMARY KEY AUTOINCREMENT,
        PresupuestoID INTEGER NOT NULL,
        TipoItem TEXT NOT NULL CHECK (TipoItem IN ('material', 'producto')),
        ItemID INTEGER NOT NULL,
        Cantidad REAL NOT NULL CHECK (Cantidad > 0),
        PrecioUnitario REAL NOT NULL CHECK (PrecioUnitario > 0),
        Subtotal REAL NOT NULL,
        FOREIGN KEY (PresupuestoID) REFERENCES Presupuestos(PresupuestoID)
    );
    """
    conn = get_connection()
    with conn:
        conn.execute(sql)
    conn.close()


if __name__ == "__main__":
    crear_tabla_detalle_presupuesto()
