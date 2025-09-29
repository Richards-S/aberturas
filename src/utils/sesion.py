def guardar_sesion(usuario):
    with open("sesion.ini", "w") as f:
        f.write(f"{usuario.Email}|{usuario.Rol}")

