import tkinter as tk
from tkinter import ttk
from utils.contraste import obtener_contraste_para_fondo 
from config.tema_config import (
    config_actual,
    aplicar_config_personalizada,
    cargar_tema_desde_ini,
    guardar_tema_en_ini
)


def crear_root_con_tema():
    root = tk.Tk()
    aplicar_config_personalizada(root)
    return root

def crear_selector_tema(root):
    combo = ttk.Combobox(root, values=["oscuro", "claro", "profesional"], state="readonly")
    tema_inicial = cargar_tema_desde_ini()
    combo.set(tema_inicial)

    def cambiar_tema(event):
        nuevo_tema = combo.get()
        guardar_tema_en_ini(nuevo_tema)
        aplicar_config_personalizada(root)

    combo.bind("<<ComboboxSelected>>", cambiar_tema)
    combo.grid(row=0, column=0, padx=10, pady=10)
    return combo

def estilo_entry():
    return {
        "bg": config_actual["entrada"],
        "fg": obtener_contraste_para_fondo(config_actual["entrada"]),
        "insertbackground": config_actual["texto"]
    }

def estilo_label():
    return {
        "bg": config_actual["fondo"],
        "fg": config_actual["texto"]
    }

def estilo_boton():
    return {
        "bg": config_actual["boton"],
        "fg": config_actual["texto"],
        "activebackground": config_actual["entrada"]
    }

def estilo_tabla(treeview):
    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview",
        background=config_actual["entrada"],
        foreground=config_actual["texto"],
        fieldbackground=config_actual["entrada"],
        rowheight=25
    )
    style.map("Treeview", background=[("selected", config_actual["boton"])])
    treeview.configure(style="Treeview")

def aplicar_estilos_a_formulario(root):
    for widget in root.winfo_children():
        clase = widget.winfo_class()
        if clase == "Entry":
            widget.configure(**estilo_entry())
        elif clase == "Label":
            widget.configure(**estilo_label())
        elif clase == "Button":
            widget.configure(**estilo_boton())
        elif clase == "TCombobox":
            widget.configure(background=config_actual["entrada"], foreground=config_actual["texto"])

