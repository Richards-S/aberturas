import sqlite3
from config.settings import MODO_SIMULADO, DB_PATH, ADMIN_EMAIL
from database.db_init import crear_tablas
from scripts.crear_admin import crear_usuario_admin
from scripts.auditoria import log_evento

# Inicializa la base de datos y crea tablas si es necesario
def inicializar_db():
    if MODO_SIMULADO:
        return  # No inicializa nada en modo simulado
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tablas = cursor.fetchall()

        if not tablas:
            crear_tablas()
            log_evento(None, "init_db", "Tablas creadas automáticamente")

        cursor.execute("SELECT COUNT(*) FROM Usuarios WHERE Email = ?", (ADMIN_EMAIL,))
        if cursor.fetchone()[0] == 0:
            crear_usuario_admin()
            log_evento(None, "init_admin", "Usuario admin creado automáticamente")

        conn.close()
        
    except Exception as e:
        import logging
        logging.error(f"Error al inicializar la base de datos: {e}")