import customtkinter as ctk
from utils.contraste import obtener_contraste_para_fondo
from config.tema_config import (
    config_actual,
    aplicar_config_personalizada,
    aplicar_tema_personalizado,
    cargar_tema_desde_ini,
    guardar_tema_en_ini
)

# ✅ Crear root con tema aplicado
def crear_root_con_tema():
    ctk.set_appearance_mode("dark")  # o "light"
    tema = cargar_tema_desde_ini()
    aplicar_tema_personalizado(tema)
    root = ctk.CTk()
    aplicar_config_personalizada(root)
    return root

# 🎛️ Selector de tema (puede ser CTkComboBox si migrás completamente)
def crear_selector_tema(root):
    combo = ctk.CTkComboBox(root, values=["oscuro", "claro", "profesional"])
    tema_inicial = cargar_tema_desde_ini()
    combo.set(tema_inicial)

    def cambiar_tema(event=None):
        nuevo_tema = combo.get()
        guardar_tema_en_ini(nuevo_tema)
        aplicar_tema_personalizado(nuevo_tema)
        aplicar_config_personalizada(root)
        aplicar_estilos_a_formulario(root)

    combo.bind("<<ComboboxSelected>>", cambiar_tema)
    combo.grid(row=0, column=0, padx=10, pady=10)
    return combo

# 🎨 Estilos para widgets clásicos (si aún usás alguno)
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

# 🧪 Estilo para Treeview clásico
def estilo_tabla(treeview):
    import tkinter.ttk as ttk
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

# 🧩 Estilos para CustomTkinter widgets
def estilo_ctk_label(widget):
    widget.configure(text_color=config_actual["texto"])

def estilo_ctk_entry(widget):
    widget.configure(
        fg_color=config_actual["entrada"],
        text_color=config_actual["texto"],
        border_color=config_actual["boton"]
    )

def estilo_ctk_button(widget):
    widget.configure(
        fg_color=config_actual["boton"],
        text_color=config_actual["texto"],
        hover_color=config_actual["entrada"]
    )

def estilo_ctk_combobox(widget):
    widget.configure(
        fg_color=config_actual["entrada"],
        text_color=config_actual["texto"],
        button_color=config_actual["boton"],
        button_hover_color=config_actual["entrada"],
        border_color=config_actual["boton"],
        dropdown_fg_color=config_actual["entrada"],
        dropdown_text_color=config_actual["texto"],
        dropdown_hover_color=config_actual["boton"]
    )

# 🧠 Aplicación automática de estilos según tipo
def aplicar_estilos_a_formulario(root):
    for widget in root.winfo_children():
        clase = widget.winfo_class()

        # Tkinter clásico
        if clase == "Entry":
            widget.configure(**estilo_entry())
        elif clase == "Label":
            widget.configure(**estilo_label())
        elif clase == "Button":
            widget.configure(**estilo_boton())

        # CustomTkinter
        elif isinstance(widget, ctk.CTkLabel):
            estilo_ctk_label(widget)
        elif isinstance(widget, ctk.CTkEntry):
            estilo_ctk_entry(widget)
        elif isinstance(widget, ctk.CTkButton):
            estilo_ctk_button(widget)
        elif isinstance(widget, ctk.CTkComboBox):
            estilo_ctk_combobox(widget)

# 🧩 Aplicación directa si querés usarlo desde otro módulo
def aplicar_estilos():
    estilo_label()
    estilo_entry()
    estilo_boton()
