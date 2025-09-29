import customtkinter as ctk
from utils.contraste import obtener_contraste_para_fondo
from config.tema_config import config_actual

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
            widget.configure(
                text_color=config_actual["texto"],
                font=ctk.CTkFont(size=14)
            )

        elif isinstance(widget, ctk.CTkEntry):
            widget.configure(
                fg_color=config_actual["entrada"],
                text_color=config_actual["texto"],
                border_color=config_actual.get("borde", config_actual["entrada"]),
                border_width=config_actual.get("ancho_borde", 1),
                corner_radius=config_actual.get("radio", 6),
                font=ctk.CTkFont(size=14)
            )

        elif isinstance(widget, ctk.CTkButton):
            widget.configure(
                fg_color=config_actual["boton"],
                text_color=config_actual["texto"],
                hover_color=config_actual["hover"],
                corner_radius=config_actual.get("radio", 6),
                font=ctk.CTkFont(size=15, weight="bold")
            )

        elif isinstance(widget, ctk.CTkComboBox):
            widget.configure(
                fg_color=config_actual["entrada"],
                text_color=config_actual["texto"],
                button_color=config_actual["boton"],
                button_hover_color=config_actual["hover"],
                border_color=config_actual.get("borde", config_actual["entrada"]),
                dropdown_fg_color=config_actual["entrada"],
                dropdown_text_color=config_actual["texto"],
                dropdown_hover_color=config_actual["boton"],
                corner_radius=config_actual.get("radio", 6),
                font=ctk.CTkFont(size=14)
            )

        elif isinstance(widget, ctk.CTkTextbox):
            widget.configure(
                fg_color=config_actual["entrada"],
                text_color=config_actual["texto"],
                border_color=config_actual.get("borde", config_actual["entrada"]),
                border_width=config_actual.get("ancho_borde", 1),
                corner_radius=config_actual.get("radio", 6),
                font=ctk.CTkFont(size=13)
            )

        elif isinstance(widget, ctk.CTkFrame):
            widget.configure(fg_color=config_actual["fondo"])

        elif isinstance(widget, ctk.CTkScrollableFrame):
            widget.configure(fg_color=config_actual["fondo"])

        # Recursividad
        if hasattr(widget, "winfo_children"):
            aplicar_estilos_a_formulario(widget)




# 🧩 Aplicación directa si querés usarlo desde otro módulo
def aplicar_estilos():
    estilo_label()
    estilo_entry()
    estilo_boton()
