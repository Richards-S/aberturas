import os
from collections import defaultdict

def analizar_ui(ruta_base="ui"):
    estructura = defaultdict(list)
    duplicados = defaultdict(list)

    for carpeta, _, archivos in os.walk(ruta_base):
        for archivo in archivos:
            if archivo.endswith(".py"):
                ruta = os.path.join(carpeta, archivo)
                nombre = archivo.replace(".py", "")
                estructura[carpeta].append(nombre)
                duplicados[nombre].append(ruta)

    print("📁 Estructura de carpetas UI:\n")
    for carpeta, modulos in estructura.items():
        print(f"📂 {carpeta}")
        for m in modulos:
            print(f"   └── {m}.py")
        print()

    print("🔍 Posibles duplicados o módulos similares:\n")
    for nombre, rutas in duplicados.items():
        if len(rutas) > 1:
            print(f"⚠️ {nombre}.py aparece en:")
            for r in rutas:
                print(f"   - {r}")
            print()

if __name__ == "__main__":
    analizar_ui()