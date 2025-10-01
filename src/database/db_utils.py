import sqlite3
import os
import csv
from datetime import datetime
import shutil
from config.settings import DB_PATH  # ✅ Usar ruta centralizada
import bcrypt
from database.db_utils import get_connection

def get_connection():
    """Devuelve una conexión SQLite con formato de fila tipo diccionario."""
    print(f"🔗 Conectando a base: {DB_PATH}")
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

def insertar_usuario_si_no_existe(email, clave_plana, rol):
    """Inserta el usuario admin si no existe por email, con hash y salt seguros."""
    conn = get_connection()
    cursor = conn.execute("SELECT 1 FROM Usuarios WHERE Email = ?", (email,))
    if cursor.fetchone() is None:
        # Generar salt y hash
        salt = bcrypt.gensalt()
        hash = bcrypt.hashpw(clave_plana.encode("utf-8"), salt).decode("utf-8")
        salt_str = salt.decode("utf-8")

        # Insertar usuario completo
        conn.execute("""
            INSERT INTO Usuarios (
                Nombre, Apellido, Email, Telefono, Rol, Estado,
                PasswordHash, Salt, FechaCreacion, UltimoAcceso
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
        """, (
            "Admin", "Admin", email, "", rol, "activo", hash, salt_str
        ))
        conn.commit()
        print("✅ Usuario admin creado con seguridad real.")
    else:
        print("ℹ️ Usuario admin ya existe.")
    conn.close()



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
    conn.commit()
    conn.close()

def insertar_configuracion_si_no_existe(tabla, campo_clave, valor_clave, campos, valores):
    """Inserta configuración por defecto si no existe el valor clave."""
    conn = get_connection()
    cursor = conn.execute(f"SELECT 1 FROM {tabla} WHERE {campo_clave} = ?", (valor_clave,))
    if cursor.fetchone() is None:
        placeholders = ", ".join("?" for _ in valores)
        conn.execute(
            f"INSERT INTO {tabla} ({campos}) VALUES ({placeholders})",
            valores
        )
        conn.commit()
        print(f"✅ Configuración insertada en '{tabla}'.")
    else:
        print(f"ℹ️ Configuración ya existe en '{tabla}'.")
    conn.close()

