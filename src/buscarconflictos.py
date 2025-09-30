import sys
import os

def buscar_conflictos(modulo):
    for root, dirs, files in os.walk("."):
        for nombre in files:
            if nombre.startswith(modulo) and nombre.endswith((".py", ".pyc")):
                print(f"⚠️ Conflicto encontrado: {os.path.join(root, nombre)}")

buscar_conflictos("sqlite3")

