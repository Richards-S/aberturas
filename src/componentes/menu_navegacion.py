#🧭 Navegación fluida entre módulos

#🖼️ Íconos visuales para cada sección

#🔄 Carga dinámica sin abrir nuevas ventanas

#🧩 Integración directa con tu sistema modular

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk  # Asegurate de tener Pillow instalado

class MenuNavegacion(tk.Frame):
    def __init__(self, master, opciones, on_seleccionar_modulo):
        super().__init__(master, width=200, bg="#e0e0e0")
        self.grid(row=0, column=0, rowspan=3, sticky="ns")
        self.grid_propagate(False)
        self.on_seleccionar_modulo = on_seleccionar_modulo
        self.iconos = {}
        self.crear_botones(opciones)

    def crear_botones(self, opciones):
        for nombre, ruta_icono in opciones.items():
            img = Image.open(ruta_icono).resize((24, 24))
            icono = ImageTk.PhotoImage(img)
            self.iconos[nombre] = icono

            btn = ttk.Button(self, text=nombre.capitalize(), image=icono, compound="left",
                             command=lambda n=nombre: self.on_seleccionar_modulo(n))
            btn.pack(fill="x", pady=5, padx=10)


{
    "cliente": "icons/cliente.png",
    "producto": "icons/producto.png",
    "presupuesto": "icons/presupuesto.png"
}
