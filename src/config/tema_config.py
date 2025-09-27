import configparser
import os

INI_PATH = os.path.abspath("tema_personalizado.ini")

config_actual = {
    "fondo": "#232946",
    "texto": "#fffffe",
    "entrada": "#121629",
    "boton": "#121629"
}

def aplicar_tema_personalizado(nombre):
    temas = {
        "oscuro": {
            "fondo": "#232946",
            "texto": "#fffffe",
            "entrada": "#121629",
            "boton": "#121629"
        },
        "claro": {
            "fondo": "#f5f6fa",
            "texto": "#2d3436",
            "entrada": "#ffffff",
            "boton": "#dfe6e9"
        },
        "profesional": {
            "fondo": "#1e1e2f",
            "texto": "#cdd6f4",
            "entrada": "#2c2c3c",
            "boton": "#3b3b4f"
        }
    }
    if nombre in temas:
        config_actual.update(temas[nombre])
        config_actual["nombre"] = nombre  # Guardamos el nombre también


def guardar_tema_en_ini(nuevo_tema):
    config = configparser.ConfigParser()
    config["Tema"] = config_actual
    config["Colores"] = config_actual  # si es un dict con strings
    with open(INI_PATH, "w") as archivo:
        config.write(archivo)


def cargar_tema_desde_ini():
    config = configparser.ConfigParser()
    tema_por_defecto = "oscuro"

    if not os.path.exists(INI_PATH):
        print("⚠️ Archivo .ini no encontrado. Creando por defecto...")
        guardar_tema_en_ini(tema_por_defecto)
        return tema_por_defecto

    try:
        config.read(INI_PATH)

        if "Tema" not in config or "actual" not in config["Tema"]:
            print("⚠️ Sección o clave faltante en .ini. Regenerando...")
            guardar_tema_en_ini(tema_por_defecto)
            return tema_por_defecto

        tema = config["Tema"]["actual"]
        if tema not in ["oscuro", "claro", "profesional"]:
            print(f"⚠️ Tema inválido en .ini: '{tema}'. Usando por defecto.")
            guardar_tema_en_ini(tema_por_defecto)
            return tema_por_defecto

        return tema

    except configparser.MissingSectionHeaderError:
        print("⚠️ Archivo .ini corrupto. Regenerando...")
        guardar_tema_en_ini(tema_por_defecto)
        return tema_por_defecto



def aplicar_config_personalizada(root):
    root.configure(bg=config_actual["fondo"])
    # Podés agregar más lógica si querés aplicar a frames, botones, etc.



