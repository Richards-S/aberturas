import bcrypt, json, os
from utils.sesion import RUTA_SESION


def cargar_usuarios():
    try:
        with open(RUTA_SESION, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    
def guardar_usuario(email, password):
    os.makedirs("config", exist_ok=True)
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    usuarios = cargar_usuarios()
    usuarios[email] = hashed
    with open(RUTA_SESION, "w") as f:
        json.dump(usuarios, f)

def credenciales_validas(email, password):
    usuarios = cargar_usuarios()
    hashed = usuarios.get(email)
    return hashed and bcrypt.checkpw(password.encode(), hashed.encode())

def resetear_contraseña(email, nueva_pass):
    usuarios = cargar_usuarios()
    if email in usuarios:
        hashed = bcrypt.hashpw(nueva_pass.encode(), bcrypt.gensalt()).decode()
        usuarios[email] = hashed
        with open(RUTA_SESION, "w") as f:
            json.dump(usuarios, f)
        return True
    return False



