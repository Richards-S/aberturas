import bcrypt

def validar_contrasena(contrasena: str, hash: str) -> bool:
    """
    Verifica si la contraseña ingresada coincide con el hash guardado.
    """
    return bcrypt.checkpw(contrasena.encode(), hash.encode())

