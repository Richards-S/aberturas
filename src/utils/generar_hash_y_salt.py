import bcrypt

def generar_hash_y_salt(contrasena: str) -> tuple[str, str]:
    """
    Genera un hash seguro y su salt correspondiente a partir de una contraseña.
    Devuelve una tupla (hash, salt), ambos como strings listos para guardar en la base de datos.
    """
    salt = bcrypt.gensalt().decode()  # salt como texto
    hash = bcrypt.hashpw(contrasena.encode(), salt.encode()).decode()  # hash como texto
    return hash, salt

def validar_contrasena(contrasena: str, hash: str) -> bool:
    """
    Verifica si la contraseña ingresada coincide con el hash guardado.
    """
    return bcrypt.checkpw(contrasena.encode(), hash.encode())

