

import sys, os

# Detecta la raíz del proyecto y agrega src/ al sys.path
ruta_actual = os.path.abspath(os.path.dirname(__file__))
src_path = os.path.abspath(os.path.join(ruta_actual, ".."))
if src_path not in sys.path:
    sys.path.insert(0, src_path)
import ast
import importlib.util


SRC_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

def obtener_archivos_py(ruta):
    archivos = []
    for root, _, files in os.walk(ruta):
        for file in files:
            if file.endswith(".py"):
                archivos.append(os.path.join(root, file))
    return archivos

def analizar_imports(archivo):
    with open(archivo, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=archivo)
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.append(node.module)
    return imports

def es_import_valido(nombre):
    try:
        spec = importlib.util.find_spec(nombre)
        return spec is not None
    except ModuleNotFoundError:
        return False

def verificar_conexion():
    print("🔍 Verificando conexión entre módulos...\n")
    errores = []
    archivos = obtener_archivos_py(SRC_PATH)

    for archivo in archivos:
        imports = analizar_imports(archivo)
        for imp in imports:
            if not es_import_valido(imp):
                errores.append(f"❌ Import roto en {archivo}: {imp} no encontrado")

    if errores:
        print("🚨 Problemas detectados:")
        for e in errores:
            print(e)
    else:
        print("✅ Todos los módulos están conectados correctamente.")

if __name__ == "__main__":
    verificar_conexion()