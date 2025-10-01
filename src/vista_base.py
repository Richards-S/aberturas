import customtkinter as ctk
from utils.contraste import obtener_contraste_para_fondo
from config.tema_config import config_actual

def aplicar_estilos_a_formulario(root):
    fuente = config_actual.get("fuente", ctk.CTkFont(size=14, weight="normal"))

    for widget in root.winfo_children():
        # CustomTkinter
        if isinstance(widget, ctk.CTkLabel):
            widget.configure(text_color=config_actual["texto"], font=fuente)

        elif isinstance(widget, ctk.CTkEntry):
            widget.configure(
                fg_color=config_actual["entrada"],
                text_color=config_actual["texto"],
                border_color=config_actual.get("borde", config_actual["entrada"]),
                border_width=config_actual.get("ancho_borde", 1),
                corner_radius=config_actual.get("radio", 6),
                font=fuente
            )

        elif isinstance(widget, ctk.CTkButton):
            widget.configure(
                fg_color=config_actual["boton"],
                text_color=config_actual["texto"],
                hover_color=config_actual["hover"],
                corner_radius=config_actual.get("radio", 6),
                font=fuente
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
                font=fuente
            )

        elif isinstance(widget, ctk.CTkTextbox):
            widget.configure(
                fg_color=config_actual["entrada"],
                text_color=config_actual["texto"],
                border_color=config_actual.get("borde", config_actual["entrada"]),
                border_width=config_actual.get("ancho_borde", 1),
                corner_radius=config_actual.get("radio", 6),
                font=fuente
            )

        elif isinstance(widget, (ctk.CTkFrame, ctk.CTkScrollableFrame)):
            widget.configure(fg_color=config_actual["fondo"])

        # Recursividad
        if hasattr(widget, "winfo_children"):
            aplicar_estilos_a_formulario(widget)
