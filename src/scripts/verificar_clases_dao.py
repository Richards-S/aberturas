import os
import ast

def obtener_clases_definidas(archivo):
    with open(archivo, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=archivo)
    clases = [node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
    return clases

def nombre_clase_esperada(nombre_archivo):
    base = os.path.splitext(os.path.basename(nombre_archivo))[0]
    if base.endswith("_dao"):
        base = base[:-4]  # elimina '_dao'
    nombre = "".join([p.capitalize() for p in base.split("_")])
    return nombre + "DAO"

def verificar_clases_dao(ruta_dao):
    print("🔍 Verificando clases DAO...\n")
    errores = []
    for root, _, files in os.walk(ruta_dao):
        for file in files:
            if file.endswith(".py") and not file.startswith("__"):
                archivo = os.path.join(root, file)
                clases = obtener_clases_definidas(archivo)
                clase_esperada = nombre_clase_esperada(file)
                if clase_esperada not in clases:
                    errores.append(f"❌ {file}: falta clase '{clase_esperada}'")

    if errores:
        print("🚨 Clases DAO faltantes:")
        for e in errores:
            print(e)
    else:
        print("✅ Todas las clases DAO están definidas correctamente.")

if __name__ == "__main__":
    ruta_dao = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "dao"))
    verificar_clases_dao(ruta_dao)