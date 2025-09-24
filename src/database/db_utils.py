# util_db.py
import sqlite3
import os
import csv
from datetime import datetime
import shutil

DB_PATH = "proyecto_aberturas.db"

def get_connection():
    """Devuelve una conexión SQLite con formato de fila tipo diccionario."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def tabla_existe(nombre_tabla):
    """Verifica si una tabla existe en la base de datos."""
    conn = get_connection()
    cursor = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
        (nombre_tabla,)
    )
    existe = cursor.fetchone() is not None
    conn.close()
    return existe

def exportar_tabla_a_csv(nombre_tabla, ruta_destino=None):
    """Exporta una tabla completa a un archivo CSV."""
    if not tabla_existe(nombre_tabla):
        raise ValueError(f"La tabla '{nombre_tabla}' no existe.")

    conn = get_connection()
    cursor = conn.execute(f"SELECT * FROM {nombre_tabla}")
    filas = cursor.fetchall()
    columnas = [col[0] for col in cursor.description]

    if not ruta_destino:
        ruta_destino = f"{nombre_tabla}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    with open(ruta_destino, mode="w", newline="", encoding="utf-8") as archivo_csv:
        writer = csv.DictWriter(archivo_csv, fieldnames=columnas)
        writer.writeheader()
        for fila in filas:
            writer.writerow(dict(fila))

    conn.close()
    print(f"✅ Tabla '{nombre_tabla}' exportada a '{ruta_destino}'.")

def generar_backup(nombre_archivo=None):
    """Genera una copia de seguridad del archivo de base de datos."""
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError("No se encontró la base de datos.")

    if not nombre_archivo:
        nombre_archivo = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"

    shutil.copy(DB_PATH, nombre_archivo)
    print(f"✅ Backup generado: {nombre_archivo}")

def restaurar_desde_backup(ruta_backup):
    """Restaura la base de datos desde un archivo de backup."""
    if not os.path.exists(ruta_backup):
        raise FileNotFoundError("No se encontró el archivo de backup.")

    shutil.copy(ruta_backup, DB_PATH)
    print(f"✅ Base de datos restaurada desde: {ruta_backup}")
def obtener_tareas_sistema():
    conn = get_connection()
    cursor = conn.execute("SELECT Modulo, Descripcion, Estado FROM TareasSistema ORDER BY Modulo")
    tareas = cursor.fetchall()
    conn.close()
    return tareas

def actualizar_estado_tarea(modulo, descripcion, nuevo_estado):
    conn = get_connection()
    conn.execute("""
        UPDATE TareasSistema
        SET Estado = ?, FechaUltimaActualizacion = CURRENT_TIMESTAMP
        WHERE Modulo = ? AND Descripcion = ?
    """, (nuevo_estado, modulo, descripcion))
    
def insertar_si_no_existe(conn, tabla, campos, valores):
    cursor = conn.execute(f"SELECT COUNT(*) FROM {tabla}")
    if cursor.fetchone()[0] == 0:
        placeholders = ", ".join("?" for _ in valores)
        conn.execute(f"INSERT INTO {tabla} ({campos}) VALUES ({placeholders})", valores)
    
    conn.commit()
    conn.close()
