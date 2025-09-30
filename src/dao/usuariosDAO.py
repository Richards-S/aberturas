import sqlite3

class UsuariosDAO:
    def __init__(self, conexion):
        self.con = conexion

    def buscar_por_email(self, email):
        cursor = self.con.cursor()
        cursor.execute("SELECT * FROM Usuarios WHERE Email = ?", (email,))
        fila = cursor.fetchone()
        if fila:
            return self._fila_a_objeto(fila)
        return None

    def crear(self, usuario):
        cursor = self.con.cursor()
        cursor.execute("""
            INSERT INTO Usuarios (Nombre, Apellido, Email, Telefono, Rol, Estado, PasswordHash, Salt, FechaCreacion, UltimoAcceso)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            usuario.Nombre, usuario.Apellido, usuario.Email, usuario.Telefono,
            usuario.Rol, usuario.Estado, usuario.PasswordHash, usuario.Salt,
            usuario.FechaCreacion, usuario.UltimoAcceso
        ))
        self.con.commit()
        usuario.UsuarioID = cursor.lastrowid  # ✅ Asignar el ID al objeto
        return usuario.UsuarioID



    def actualizar_ultimo_acceso(self, usuario_id):
        cursor = self.con.cursor()
        cursor.execute("UPDATE Usuarios SET UltimoAcceso = datetime('now') WHERE UsuarioID = ?", (usuario_id,))
        self.con.commit()

    def guardar_token(self, email, token):
        cursor = self.con.cursor()
        cursor.execute("UPDATE Usuarios SET Estado = ? WHERE Email = ?", (f"TOKEN:{token}", email))
        self.con.commit()

    def validar_token(self, email, token):
        cursor = self.con.cursor()
        cursor.execute("SELECT Estado FROM Usuarios WHERE Email = ?", (email,))
        fila = cursor.fetchone()
        return fila and fila[0] == f"TOKEN:{token}"

    def actualizar_password(self, email, hash, salt):
        cursor = self.con.cursor()
        cursor.execute("""
            UPDATE Usuarios SET PasswordHash = ?, Salt = ?, Estado = 'Activo'
            WHERE Email = ?
        """, (hash, salt, email))
        self.con.commit()

    def _fila_a_objeto(self, fila):
        from modelos.usuarios import Usuarios
        return Usuarios(*fila)


    def validar_credenciales(self, email, contrasena):
        cursor = self.con.cursor()
        cursor.execute(
            "SELECT * FROM Usuarios WHERE Email = ? AND Contrasena = ?",
            (email, contrasena)
        )
        fila = cursor.fetchone()
        if fila:
            return self._fila_a_objeto(fila)
        return None






