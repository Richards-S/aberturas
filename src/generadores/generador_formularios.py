#🧩 Formularios automáticos según la tabla

#✅ Validación visual y lógica integrada

#🔄 CRUD completo con confirmación y auditoría

#📦 Escalabilidad: agregás una tabla y ya tenés su formulario

import tkinter as tk
from tkinter import ttk


def generar_formulario(tabla, conexion, gestor_callback):
    columnas = obtener_columnas_por_pragma(tabla, conexion)

    class FormularioDinamico(tk.Frame):
        def __init__(self, master):
            super().__init__(master)
            self.entries = {}
            self.id_actual = None
            self.grid(padx=10, pady=10)
            self.crear_widgets()
            self.gestor = gestor_callback(self)

        def crear_widgets(self):
            for i, campo in enumerate(columnas):
                if campo == "id":
                    continue
                label = ttk.Label(self, text=campo.capitalize() + ":")
                label.grid(row=i, column=0, sticky="w", pady=2)
                entry = ttk.Entry(self)
                entry.grid(row=i, column=1, pady=2)
                self.entries[campo] = entry

            ttk.Button(self, text="Guardar", command=self.on_guardar).grid(row=len(columnas), column=0, pady=10)
            ttk.Button(self, text="Actualizar", command=self.on_actualizar).grid(row=len(columnas), column=1, pady=10)

        def on_guardar(self):
            campos = {campo: entry.get() for campo, entry in self.entries.items()}
            self.gestor.guardar(campos)

        def on_actualizar(self):
            campos = {campo: entry.get() for campo, entry in self.entries.items()}
            self.gestor.actualizar(self.id_actual, campos)

        def limpiar_formulario(self):
            for entry in self.entries.values():
                entry.delete(0, tk.END)

        def actualizar_tabla(self):
            pass  # Aquí podrías integrar un Treeview si querés

    return FormularioDinamico

def obtener_columnas_por_pragma(tabla, conexion):
    cursor = conexion.execute(f"PRAGMA table_info({tabla})")
    return [fila["name"] for fila in cursor.fetchall()]

    
