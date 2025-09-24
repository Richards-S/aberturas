import os

def crear_init_en_subcarpetas(ruta_base):
    for root, dirs, files in os.walk(ruta_base):
        if any(f.endswith(".py") for f in files):
            init_path = os.path.join(root, "__init__.py")
            if not os.path.exists(init_path):
                with open(init_path, "w", encoding="utf-8") as f:
                    f.write("# Paquete inicializado\n")
                print(f"✅ Creado: {init_path}")
            else:
                print(f"✔️ Ya existe: {init_path}")

if __name__ == "__main__":
    ruta_src = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
    crear_init_en_subcarpetas(ruta_src)