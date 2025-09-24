import os
from utils.utils import registrar_log
from database.db_utils import get_connection

VALIDACIONES_CLAVE = ["if not", "isinstance", "SELECT", "WHERE"]

def tiene_validaciones(ruta):
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            contenido = f.read()
            return all(v in contenido for v in VALIDACIONES_CLAVE)
    except Exception as e:
        registrar_log(f"Error al leer {ruta}: {e}")
        return False

def actualizar_tareas_dao():
    dao_dir = "dao"
    conn = get_connection()
    actualizadas = 0

    for archivo in os.listdir(dao_dir):
        if archivo.endswith(".py") and archivo != "__init__.py":
            ruta = os.path.join(dao_dir, archivo)
            nombre_modulo = archivo.replace(".py", "")
            if tiene_validaciones(ruta):
                descripcion = f"Agregar validaciones en métodos DAO ({nombre_modulo})"
                conn.execute("""
                    UPDATE TareasSistema
                    SET Estado = '✅'
                    WHERE Modulo = 'DAO' AND Descripcion LIKE ?
                """, (f"%{nombre_modulo}%",))
                actualizadas += 1
                registrar_log(f"✅ Validaciones detectadas en {nombre_modulo}. Tarea marcada como completada.")

    conn.commit()
    conn.close()
    print(f"✅ Tareas actualizadas: {actualizadas}")