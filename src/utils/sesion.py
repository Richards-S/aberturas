import os

RUTA_SESION = "sesion.txt"

def guardar_sesion(email):
    with open(RUTA_SESION, "w") as archivo:
        archivo.write(email)

def cargar_sesion():
    if os.path.exists(RUTA_SESION):
        with open(RUTA_SESION, "r") as archivo:
            return archivo.read().strip()
    return None

def borrar_sesion():
    if os.path.exists(RUTA_SESION):
        os.remove(RUTA_SESION)

