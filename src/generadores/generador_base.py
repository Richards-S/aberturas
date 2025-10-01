import sqlite3
import os

def obtener_tablas_y_campos(db_path):
    if not os.path.exists(db_path):
        print(f"❌ Base de datos no encontrada: {db_path}")
        return {}

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tablas = [fila[0] for fila in cursor.fetchall()]

    entidades = {}
    for tabla in tablas:
        cursor.execute(f"PRAGMA table_info({tabla})")
        campos = [fila[1] for fila in cursor.fetchall()]
        entidades[tabla] = campos

    conn.close()
    return entidades

def nombre_clase(tabla):
    return ''.join(p.capitalize() for p in tabla.split('_'))

def generar_estructura(entidades, base_path=None):
    if base_path is None:
        base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

    print(f"📁 Generando estructura en: {base_path}")

    os.makedirs(os.path.join(base_path, "modelos"), exist_ok=True)
    os.makedirs(os.path.join(base_path, "dao"), exist_ok=True)
    os.makedirs(os.path.join(base_path, "gestores"), exist_ok=True)
    os.makedirs(os.path.join(base_path, "IU", "formularios"), exist_ok=True)

    for nombre, campos in entidades.items():
        clase = nombre_clase(nombre)
        print(f"🧬 Procesando entidad: {nombre}")

        # Modelo
        modelo_path = os.path.join(base_path, "modelos", f"{nombre}.py")
        if not os.path.exists(modelo_path):
            with open(modelo_path, "w", encoding="utf-8") as f:
                f.write("# Archivo generado automáticamente\n")
                f.write(f"class {clase}:\n")
                f.write("    def __init__(self, " + ", ".join(campos) + "):\n")
                for campo in campos:
                    f.write(f"        self.{campo} = {campo}\n")
        else:
            print(f"🔁 Modelo ya existe, omitido: {modelo_path}")

        # DAO
        dao_path = os.path.join(base_path, "dao", f"{nombre}_dao.py")
        if not os.path.exists(dao_path):
            with open(dao_path, "w", encoding="utf-8") as f:
                f.write("# Archivo generado automáticamente\n")
                f.write(f"class {clase}DAO:\n")
                f.write(f"    campos_entidad = {campos}\n")
                f.write("    def __init__(self):\n")
                f.write("        pass  # lógica de conexión\n")
        else:
            print(f"🔁 DAO ya existe, omitido: {dao_path}")

        # Gestor
        gestor_path = os.path.join(base_path, "gestores", f"gestor_{nombre}.py")
        if not os.path.exists(gestor_path):
            with open(gestor_path, "w", encoding="utf-8") as f:
                f.write("# Archivo generado automáticamente\n")
                f.write(f"from dao.{nombre}_dao import {clase}DAO\n\n")
                f.write(f"class Gestor{clase}:\n")
                f.write("    def __init__(self):\n")
                f.write(f"        self.dao = {clase}DAO()\n")
        else:
            print(f"🔁 Gestor ya existe, omitido: {gestor_path}")

        # Formulario Tkinter
        form_path = os.path.join(base_path, "IU", "formularios", f"form_{nombre}.py")
        if not os.path.exists(form_path):
            with open(form_path, "w", encoding="utf-8") as f:
                f.write("# Archivo generado automáticamente\n")
                f.write("import tkinter as tk\nfrom tkinter import ttk\n\n")
                f.write(f"class Form{clase}(ttk.Frame):\n")
                f.write("    def __init__(self, master):\n")
                f.write("        super().__init__(master)\n")
                f.write("        self.campos = {}\n")
                f.write("        self._construir_formulario()\n\n")
                f.write("    def _construir_formulario(self):\n")
                for i, campo in enumerate(campos):
                    f.write(f"        ttk.Label(self, text='{campo.capitalize()}').grid(row={i}, column=0, sticky='w')\n")
                    f.write(f"        var_{campo} = tk.StringVar()\n")
                    f.write(f"        ttk.Entry(self, textvariable=var_{campo}).grid(row={i}, column=1, sticky='ew')\n")
                    f.write(f"        self.campos['{campo}'] = var_{campo}\n")
        else:
            print(f"🔁 Formulario ya existe, omitido: {form_path}")
