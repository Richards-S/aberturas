import configparser
import os
import sys
import customtkinter as ctk
from tkinter import messagebox

INI_PATH = os.path.join(os.path.dirname(__file__), "tema_personalizado.ini")

# 🎨 Diccionario de colores activos
config_actual = {
    "fondo": "#232946",
    "texto": "#fffffe",
    "entrada": "#121629",
    "boton": "#121629",
    "nombre": "oscuro"
}

# 🎨 Temas disponibles
temas = {
    "oscuro": {
        "fondo": "#201D1D",         # negro profundo
        "entrada": "#4B4A4A",       # gris carbón suave
        "texto": "#EAEAEA",         # gris claro
        "boton": "#24292F",         # azul moderno
        "hover": "#2D394C",
    },
    "claro": {
        "fondo": "#9ea0a9",
        "texto": "#2d3436",
        "entrada": "#ffffff",
        "boton": "#495B62",
        "hover": "#525966",
    },
    "profesional": {
        "fondo": "#1e1e2f",
        "texto": "#cdd6f4",
        "entrada": "#2c2c3c",
        "boton": "#303050",
        "hover": "#2F4161",
    }
    
}
# 🧩 Aplicar tema por nombre
def aplicar_tema_personalizado(nombre):
    if nombre in temas:
        config_actual.update(temas[nombre])
        config_actual["nombre"] = nombre

# 💾 Guardar tema en archivo .ini
def guardar_tema_en_ini(nuevo_tema):
    config = configparser.ConfigParser()
    config["Tema"] = {"actual": nuevo_tema}
    config["Colores"] = {k: str(v) for k, v in config_actual.items()}
    try:
        with open(INI_PATH, "w") as archivo:
            config.write(archivo)
        print(f"✅ Tema guardado en {INI_PATH}")
    except Exception as e:
        print(f"💥 Error al guardar .ini: {e}")

# 📥 Cargar tema desde archivo .ini
def cargar_tema_desde_ini():
    config = configparser.ConfigParser()
    tema_por_defecto = "oscuro"

    if not os.path.exists(INI_PATH):
        print("⚠️ Archivo .ini no encontrado. Creando por defecto...")
        guardar_tema_en_ini(tema_por_defecto)
        aplicar_tema_personalizado(tema_por_defecto)
        return tema_por_defecto

    try:
        config.read(INI_PATH)

        if "Tema" not in config or "actual" not in config["Tema"]:
            print("⚠️ Sección o clave faltante en .ini. Regenerando...")
            guardar_tema_en_ini(tema_por_defecto)
            aplicar_tema_personalizado(tema_por_defecto)
            return tema_por_defecto

        tema = config["Tema"]["actual"]
        if tema not in temas:
            print(f"⚠️ Tema inválido en .ini: '{tema}'. Usando por defecto.")
            guardar_tema_en_ini(tema_por_defecto)
            aplicar_tema_personalizado(tema_por_defecto)
            return tema_por_defecto

        aplicar_tema_personalizado(tema)
        return tema

    except configparser.MissingSectionHeaderError:
        print("⚠️ Archivo .ini corrupto. Regenerando...")
        guardar_tema_en_ini(tema_por_defecto)
        aplicar_tema_personalizado(tema_por_defecto)
        return tema_por_defecto

# 🎨 Aplicar fondo al root (compatible con Tk y CTk)
def aplicar_config_personalizada(root):
    try:
        root.configure(fg_color=config_actual["fondo"])  # CustomTkinter
    except Exception:
        root.configure(bg=config_actual["fondo"])        # Tkinter clásico

# 🔄 Reiniciar la aplicación
def reiniciar_aplicacion():
    print("🔄 Reiniciando aplicación...")
    os.execv(sys.executable, ['python'] + sys.argv)

# 🟦 Crear selector de tema con reinicio si cambia

def crear_selector_tema(master):
    combo = ctk.CTkComboBox(master, values=list(temas.keys()))
    combo.set(config_actual.get("nombre", "oscuro"))
    combo.grid(row=0, column=0, padx=10, pady=10)

    boton_aplicar = ctk.CTkButton(master, text="Aplicar tema", state="disabled")
    boton_aplicar.grid(row=0, column=1, padx=10, pady=10)

    def on_selector_change(valor):
        nuevo = combo.get()
        boton_aplicar.configure(state="normal" if valor != config_actual["nombre"] else "disabled")

    def aplicar_cambio():
        nuevo_tema = combo.get()
        tema_actual = config_actual.get("nombre", "oscuro")

        if nuevo_tema != tema_actual:
            from tkinter import messagebox
            respuesta = messagebox.askyesno(
                "Aplicar tema",
                f"¿Aplicar el tema '{nuevo_tema}' ahora?\nEsto reiniciará la aplicación."
            )
            if respuesta:
                if os.path.exists(INI_PATH):
                    os.remove(INI_PATH)
                aplicar_tema_personalizado(nuevo_tema)
                guardar_tema_en_ini(nuevo_tema)
                reiniciar_aplicacion()
            else:
                combo.set(tema_actual)
                boton_aplicar.configure(state="disabled")

    combo.configure(command=on_selector_change)
    boton_aplicar.configure(command=aplicar_cambio)

    return combo
