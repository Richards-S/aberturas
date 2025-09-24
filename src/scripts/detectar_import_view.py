import os

def buscar_imports_view(ruta_base):
    print("🔍 Buscando imports que usan 'view.'...\n")
    for carpeta, _, archivos in os.walk(ruta_base):
        for archivo in archivos:
            if archivo.endswith(".py"):
                ruta_archivo = os.path.join(carpeta, archivo)
                with open(ruta_archivo, "r", encoding="utf-8") as f:
                    lineas = f.readlines()
                for i, linea in enumerate(lineas):
                    if "from view." in linea or "import view." in linea:
                        print(f"{ruta_archivo} [línea {i+1}]: {linea.strip()}")

if __name__ == "__main__":
    buscar_imports_view(".")  # Escanea desde la raíz del proyecto