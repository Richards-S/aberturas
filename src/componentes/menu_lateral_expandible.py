#🧭 Navegación clara y jerárquica

#📂 Submenús organizados por módulo

#🔄 Acciones conectadas a tu backend modular

#🧩 Integración directa con formularios, DAOs, gestores y Treeviews

import tkinter as tk
from tkinter import ttk


class MenuLateralExpandible(tk.Frame):
    def __init__(self, master, estructura_menu, acciones_callback):
        super().__init__(master, width=250, bg="#f0f0f0")
        self.grid(row=0, column=0, rowspan=3, sticky="ns")
        self.grid_propagate(False)
        self.estructura_menu = estructura_menu
        self.acciones_callback = acciones_callback
        self.submenus_visibles = {}
        self.crear_menu()

    
    def crear_menu(self):
        for modulo, acciones in self.estructura_menu.items():
            btn_modulo = ttk.Button(self, text=modulo.capitalize(), command=lambda m=modulo: self.toggle_submenu(m))
            btn_modulo.pack(fill="x", pady=2, padx=10)

            frame_submenu = tk.Frame(self, bg="#f8f8f8")
            for accion in acciones:
                btn_accion = ttk.Button(frame_submenu, text=f"• {accion.capitalize()}",
                                        command=lambda m=modulo, a=accion: self.acciones_callback(m, a))
                btn_accion.pack(fill="x", padx=20, pady=1)

            frame_submenu.pack(fill="x", padx=5)
            frame_submenu.pack_forget()
            self.submenus_visibles[modulo] = frame_submenu

    def toggle_submenu(self, modulo):
        frame = self.submenus_visibles[modulo]
        if frame.winfo_ismapped():
            frame.pack_forget()
        else:
            frame.pack(fill="x", padx=5)
            
    estructura_menu = {
    "cliente": ["agregar", "editar", "eliminar", "buscar", "listar"],
    "producto": ["agregar", "editar", "eliminar", "buscar", "listar"],
    "presupuesto": ["crear", "editar", "ver detalle", "exportar", "listar"]
}
