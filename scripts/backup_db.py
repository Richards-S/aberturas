# Backup de la base de datos SQLite
import shutil
import datetime
import os


def backup_db():
    origen = os.path.abspath("proyecto_aberturas.db")
    fecha = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    destino = os.path.abspath(f"backup_db_{fecha}.sqlite")
    if os.path.exists(origen):
        shutil.copy2(origen, destino)
        print(f"Backup realizado: {destino}")
    else:
        print("No se encontró la base de datos.")


if __name__ == "__main__":
    backup_db()
