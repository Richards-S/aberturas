import json
from database.db_utils import get_connection
from utils.utils import registrar_log, es_estado_valido

def cargar_tareas_proyecto():
    ruta_json = "data/tareas_proyecto.json"
    try:
        with open(ruta_json, "r", encoding="utf-8") as f:
            tareas = json.load(f)
    except FileNotFoundError:
        registrar_log(f"⚠️ Archivo no encontrado: {ruta_json}")
        return

    conn = get_connection()
    nuevas = 0
    for tarea in tareas:
        modulo = tarea.get("Modulo")
        descripcion = tarea.get("Descripcion")
        estado = tarea.get("Estado")

        if not modulo or not descripcion or not es_estado_valido(estado):
            registrar_log(f"❌ Tarea inválida: {tarea}")
            continue

        conn.execute("""
            INSERT INTO TareasSistema (Modulo, Descripcion, Estado)
            SELECT ?, ?, ?
            WHERE NOT EXISTS (
                SELECT 1 FROM TareasSistema WHERE Modulo = ? AND Descripcion = ?
            )
        """, (modulo, descripcion, estado, modulo, descripcion))
        nuevas += 1

    conn.commit()
    conn.close()
    registrar_log(f"✅ Se cargaron {nuevas} tareas del proyecto.")
    print(f"✅ Tareas cargadas: {nuevas}")