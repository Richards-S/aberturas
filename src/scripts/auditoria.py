import logging
import sqlite3
from datetime import datetime

def registrar_evento_auditoria(usuario_id, accion, descripcion):
    try:
        conn = sqlite3.connect("data/aberturas.db")
        cursor = conn.cursor()
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("""
            INSERT INTO Auditoria (UsuarioID, Fecha, Accion, Descripcion)
            VALUES (?, ?, ?, ?)
        """, (usuario_id, fecha, accion, descripcion))
        conn.commit()
        conn.close()
    except Exception as e:
        logging.error(f"Error al registrar auditoría: {e}")
        
def log_evento(usuario_id, accion, descripcion):
    registrar_evento_auditoria(usuario_id, accion, descripcion)
    logging.info(f"[AUDITORÍA] UsuarioID={usuario_id} | Acción={accion} | Descripción={descripcion}")