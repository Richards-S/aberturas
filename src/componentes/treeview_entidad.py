#📋 Visualización clara de los datos

#🖱️ Edición directa desde selección

#🔄 Sincronización con el formulario

#🧩 Listo para integrarse en pestañas o paneles del dashboard


import tkinter as tk
from tkinter import ttk


class TreeviewEntidad(ttk.Treeview):
    def __init__(self, master, columnas, on_seleccionar_callback):
        super().__init__(master, columns=columnas, show="headings", selectmode="browse")
        self.columnas = columnas
        self.on_seleccionar_callback = on_seleccionar_callback

        for col in columnas:
            self.heading(col, text=col.capitalize())
            self.column(col, width=100)

        self.bind("<<TreeviewSelect>>", self.on_seleccionar)

    def cargar_datos(self, lista_objetos):
        self.delete(*self.get_children())
        for obj in lista_objetos:
            valores = [getattr(obj, col) for col in self.columnas]
            self.insert("", "end", values=valores)

    def on_seleccionar(self, event):
        item = self.selection()
        if item:
            valores = self.item(event)["values"]
            self.on_seleccionar_callback(valores)

    #🔄 Estilo visual aplicado sobre root
    #🧩 Modularidad: se puede cambiar el tema sin tocar lógica
    #📊 Mejora la experiencia visual
    #🧼 Profesionalismo y coherencia estética




