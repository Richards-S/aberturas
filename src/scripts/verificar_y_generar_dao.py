import os
import ast

def obtener_clases_con_metodos(archivo):
    with open(archivo, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=archivo)
    clases = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            metodos = [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
            clases[node.name] = metodos
    return clases

def nombre_clase_esperada(nombre_archivo):
    base = os.path.splitext(os.path.basename(nombre_archivo))[0]
    if base.endswith("_dao"):
        base = base[:-4]
    nombre = "".join([p.capitalize() for p in base.split("_")])
    return nombre + "DAO"

def generar_esqueleto_clase(archivo, clase):
    with open(archivo, "a", encoding="utf-8") as f:
        f.write(f"\n\nclass {clase}:\n    def __init__(self):\n        pass\n")
    print(f"🛠️ Clase '{clase}' generada en {archivo}")

def verificar_y_generar_dao(ruta_dao):
    print("🔍 Verificando clases DAO...\n")
    for root, _, files in os.walk(ruta_dao):
        for file in files:
            if file.endswith(".py") and not file.startswith("__"):
                archivo = os.path.join(root, file)
                clase_esperada = nombre_clase_esperada(file)
                clases = obtener_clases_con_metodos(archivo)

                if clase_esperada not in clases:
                    # Detectar si hay funciones sueltas
                    with open(archivo, "r", encoding="utf-8") as f:
                        tree = ast.parse(f.read(), filename=archivo)
                    funciones_sueltas = [node.name for node in tree.body if isinstance(node, ast.FunctionDef)]

                    if funciones_sueltas:
                        print(f"ℹ️ {file}: contiene funciones sueltas → se asume módulo funcional, no se genera clase")
                    else:
                        print(f"❌ {file}: falta clase '{clase_esperada}' → generando...")
                        generar_esqueleto_clase(archivo, clase_esperada)

if __name__ == "__main__":
    ruta_dao = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "dao"))
    verificar_y_generar_dao(ruta_dao)