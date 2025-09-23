# Carga datos de ejemplo en la base de datos
import sqlite3
from datetime import datetime


def seed():
    db = "proyecto_aberturas.db"
    conn = sqlite3.connect(db)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with conn:
            # Ejemplo: insertar un cliente
            conn.execute(
                """INSERT OR IGNORE INTO Clientes (Nombre, CUIT_DNI, Estado, FechaAlta) VALUES (?, ?, ?, ?)""",
                ("Cliente Demo", "20123456789", "Activo", now),
            )
            # Ejemplo: insertar un material
            conn.execute(
                """INSERT OR IGNORE INTO Materiales (CodigoMaterial, Nombre, ProveedorID, Estado) VALUES (?, ?, ?, ?)""",
                ("MAT001", "Aluminio", 1, "Activo"),
            )
        print("Datos de ejemplo insertados.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    seed()
