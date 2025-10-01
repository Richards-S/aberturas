from dao.base_dao import BaseDAO
from modelos.usuarios import Usuarios
import sqlite3

class UsuariosDAO(BaseDAO):
    def __init__(self, conexion):
        super().__init__(modelo_cls=Usuarios, tabla="Usuarios", id_campo="UsuarioID")
        self.con = conexion  # Conservamos acceso directo si necesitás operaciones manuales

    # 🔐 Validar credenciales (no cubierto por BaseDAO)
    def validar_credenciales(self, email, contrasena):
        cursor = self.con.cursor()
        cursor.execute(
            "SELECT * FROM Usuarios WHERE Email = ? AND Contrasena = ?",
            (email, contrasena)
        )
        fila = cursor.fetchone()
        return self.modelo_cls(*fila) if fila else None

    # 🕒 Actualizar último acceso
    def actualizar_ultimo_acceso(self, usuario_id):
        cursor = self.con.cursor()
        cursor.execute("UPDATE Usuarios SET UltimoAcceso = datetime('now') WHERE UsuarioID = ?", (usuario_id,))
        self.con.commit()

    # 🔑 Guardar token temporal en Estado
    def guardar_token(self, email, token):
        cursor = self.con.cursor()
        cursor.execute("UPDATE Usuarios SET Estado = ? WHERE Email = ?", (f"TOKEN:{token}", email))
        self.con.commit()

    # ✅ Validar token
    def validar_token(self, email, token):
        cursor = self.con.cursor()
        cursor.execute("SELECT Estado FROM Usuarios WHERE Email = ?", (email,))
        fila = cursor.fetchone()
        return fila and fila[0] == f"TOKEN:{token}"

    # 🔐 Actualizar contraseña y activar usuario
    def actualizar_password(self, email, hash, salt):
        cursor = self.con.cursor()
        cursor.execute("""
            UPDATE Usuarios SET PasswordHash = ?, Salt = ?, Estado = 'Activo'
            WHERE Email = ?
        """, (hash, salt, email))
        self.con.commit()
    def buscar_por_email(self, email):
        resultados = self.filtrar_por(Email=email)
        return resultados[0] if resultados else None






