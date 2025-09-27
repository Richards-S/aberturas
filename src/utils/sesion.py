import json
import os

RUTA_SESION = "config/sesion.json"

def credenciales_validas(email, password):
    # Simulación de validación. Reemplazá con tu lógica real.
    return email == "admin@example.com" and password == "1234"

def guardar_sesion(email):
    os.makedirs("config", exist_ok=True)
    with open(RUTA_SESION, "w") as f:
        json.dump({"email": email}, f)

def cargar_sesion():
    try:
        with open(RUTA_SESION, "r") as f:
            return json.load(f).get("email", "")
    except FileNotFoundError:
        return ""

