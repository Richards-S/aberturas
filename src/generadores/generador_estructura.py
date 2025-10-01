import os
from generadores.generador_base import obtener_tablas_y_campos, generar_estructura
from config.settings import DB_PATH

def ejecutar_generador(base_path=os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))):
    try:
        from database.db_utils import insertar_usuario_si_no_existe

        print("🔐 Creando usuario por defecto...")
        insertar_usuario_si_no_existe("admin@admin.com", "admin", "admin")
        print("✅ Usuario verificado o creado.")

        print("⚙️ Ejecutando generador de estructura...")
        entidades = obtener_tablas_y_campos(DB_PATH)
        if not entidades:
            print("⚠️ No se encontraron tablas en la base de datos.")
            return

        generar_estructura(entidades, base_path)
        print("✅ Generador ejecutado correctamente.")

    except Exception as e:
        import logging
        logging.error(f"Error en ejecutar_generador: {e}")
        print("💥 Error al ejecutar el generador:", e)
