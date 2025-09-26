#🔍 Detecta columnas automáticamente desde la base de datos

#🧱 Genera modelos (cliente.py, producto.py, etc.)

#⚙️ Genera DAOs (cliente_dao.py, producto_dao.py, etc.)

#🏭 Incluye un DAOFactory para instanciarlos dinámicamente

#🧪 Te permite probarlo con un script que recorre todas las tablas

# generador_modelos.py
import sqlite3
import os


# Obtener columnas usando PRAGMA o SELECT
def obtener_columnas_por_pragma(tabla, conexion):
    cursor = conexion.execute(f"PRAGMA table_info({tabla})")
    return [fila["name"] for fila in cursor.fetchall()]

# Otra opción usando SELECT
def obtener_columnas_por_select(tabla, conexion):
    cursor = conexion.execute(f"SELECT * FROM {tabla} LIMIT 1")
    return [desc[0] for desc in cursor.description]

# Generar clase modelo
def generar_modelo(tabla, columnas):
    clase = f"class {tabla.capitalize()}:\n"
    clase += "    def __init__(self, " + ", ".join([f"{col}=None" for col in columnas]) + "):\n"
    for col in columnas:
        clase += f"        self.{col} = {col}\n"
    return clase

# Generar DAO básico
def generar_dao(tabla):
    nombre_clase = tabla.capitalize()
    return f"""from dao.base_dao import BaseDAO
    from modelos.{tabla} import {nombre_clase}
    class {nombre_clase}DAO(BaseDAO):
        def __init__(self):
            super().__init__(modelo_cls={nombre_clase}, tabla="{tabla}", id_campo="id")
"""
# Generar archivos para una tabla
def generar_archivos_para_tabla(tabla, conexion):
    columnas = obtener_columnas_por_pragma(tabla, conexion)

    modelo_code = generar_modelo(tabla, columnas)
    dao_code = generar_dao(tabla)

    os.makedirs("modelos", exist_ok=True)
    os.makedirs("dao", exist_ok=True)

    with open(f"modelos/{tabla}.py", "w", encoding="utf-8") as f:
        f.write(modelo_code)

    with open(f"dao/{tabla}_dao.py", "w", encoding="utf-8") as f:
        f.write(dao_code)

    print(f"✔ Archivos generados para tabla '{tabla}'")
    
    # 