# Actualiza precios de materiales y productos
import sqlite3

# Actualiza los precios en la base de datos aumentando un porcentaje dado (por defecto 10%)
def update_prices(factor=1.10):
    db = "proyecto_aberturas.db"
    conn = sqlite3.connect(db)
    try:
        with conn:
            # Actualizar precios de materiales
            conn.execute("UPDATE Materiales SET Precio = Precio * ?", (factor,))
            # Actualizar precios de productos terminados
            conn.execute(
                "UPDATE ProductosTerminados SET Precio = Precio * ?", (factor,)
            )
        print(f"Precios actualizados con factor {factor}.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    update_prices()
