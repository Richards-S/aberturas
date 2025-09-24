

# Script para generar DAO simulados basados en los DAO reales
import os
import ast

def extraer_metodos_publicos(archivo, clase_objetivo):
    with open(archivo, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=archivo)

    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and node.name == clase_objetivo:
            return [n.name for n in node.body if isinstance(n, ast.FunctionDef) and not n.name.startswith("_")]
    return []

def nombre_clase_esperada(nombre_archivo):
    base = os.path.splitext(os.path.basename(nombre_archivo))[0]
    if base.endswith("_dao"):
        base = base[:-4]
    nombre = "".join([p.capitalize() for p in base.split("_")])
    return nombre + "DAO"

def generar_clase_fake(nombre_clase, metodos):
    clase = f"\nclass {nombre_clase}Fake:\n    def __init__(self):\n        print(\"🧪 Simulador activo: {nombre_clase}Fake\")\n"
    for metodo in metodos:
        clase += f"    def {metodo}(self, *args, **kwargs):\n        print(\"🔧 Método simulado: {metodo}\")\n        return []\n"
    return clase

def generar_simulados(ruta_dao, ruta_destino):
    simulados = "# DAO simulados generados automáticamente\n"
    for file in os.listdir(ruta_dao):
        if file.endswith("_dao.py") and not file.startswith("__"):
            archivo = os.path.join(ruta_dao, file)
            clase_real = nombre_clase_esperada(file)
            metodos = extraer_metodos_publicos(archivo, clase_real)
            simulados += generar_clase_fake(clase_real, metodos)

    with open(ruta_destino, "w", encoding="utf-8") as f:
        f.write(simulados.strip())
    print(f"✅ DAO simulados generados en: {ruta_destino}")

if __name__ == "__main__":
    base = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    ruta_dao = os.path.join(base, "dao")
    ruta_destino = os.path.join(ruta_dao, "simulados_dao.py")
    generar_simulados(ruta_dao, ruta_destino)