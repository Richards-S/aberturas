import sqlite3, hashlib, os
from datetime import datetime, timedelta

#usuario admin de prueba
def crear_usuario_admin():
    db = "proyecto_aberturas.db"
    conn = sqlite3.connect(db)
    email = "admin@admin.com"
    password = "admin123"
    salt = os.urandom(8).hex()
    password_hash = hashlib.sha256((password + salt).encode()).hexdigest()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with conn:
            conn.execute(
                """
                INSERT INTO Usuarios (Nombre, Apellido, Email, Telefono, Rol, Estado, PasswordHash, Salt, FechaCreacion, UltimoAcceso, IntentosFallidos, BloqueadoHasta)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    "Admin",
                    "Principal",
                    email,
                    "123456789",
                    "Administrador",
                    "Activo",
                    password_hash,
                    salt,
                    now,
                    now,
                    0,
                    None,
                ),
            )
        print(f"Usuario admin creado: {email} / {password}")
    except sqlite3.IntegrityError:
        print("El usuario admin ya existe.")
    finally:
        conn.close()


if __name__ == "__main__":
    crear_usuario_admin()
