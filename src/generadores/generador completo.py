import sqlite3

def obtener_tablas_y_campos(db_path):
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

import os

def generar_estructura(entidades, base_path="."):
    os.makedirs(f"{base_path}/modelos", exist_ok=True)
    os.makedirs(f"{base_path}/dao", exist_ok=True)
    os.makedirs(f"{base_path}/gestores", exist_ok=True)
    os.makedirs(f"{base_path}/IU/formularios", exist_ok=True)

    for nombre, campos in entidades.items():
        clase = nombre.capitalize()

        # Modelo
        with open(f"{base_path}/modelos/{nombre}.py", "w", encoding="utf-8") as f:
            f.write(f"class {clase}:\n")
            f.write("    def __init__(self, " + ", ".join(campos) + "):\n")
            for campo in campos:
                f.write(f"        self.{campo} = {campo}\n")

        # DAO
        with open(f"{base_path}/dao/{nombre}_dao.py", "w", encoding="utf-8") as f:
            f.write(f"class {clase}DAO:\n")
            f.write(f"    campos_entidad = {campos}\n")
            f.write("    def __init__(self):\n")
            f.write("        pass  # lógica de conexión\n")

        # Gestor
        with open(f"{base_path}/gestores/gestor_{nombre}.py", "w", encoding="utf-8") as f:
            f.write(f"from dao.{nombre}_dao import {clase}DAO\n\n")
            f.write(f"class Gestor{clase}:\n")
            f.write("    def __init__(self):\n")
            f.write(f"        self.dao = {clase}DAO()\n")

        # Formulario Tkinter
        with open(f"{base_path}/IU/formularios/form_{nombre}.py", "w", encoding="utf-8") as f:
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

        

        db_path = "mi_base.db"
    entidades = obtener_tablas_y_campos(db_path)
    generar_estructura(entidades)

