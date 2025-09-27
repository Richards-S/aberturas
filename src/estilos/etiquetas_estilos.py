from tkinter import ttk
from config.tema_config import config_actual

def es_color_oscuro(hex_color):
    r, g, b = [int(hex_color[i:i+2], 16) for i in (1, 3, 5)]
    luminancia = 0.299*r + 0.587*g + 0.114*b
    return luminancia < 128

def color_texto_contraste(fondo):
    return "#ffffff" if es_color_oscuro(fondo) else "#000000"

def aplicar_estilo_etiqueta(config=None):
    if config is None:
        config = config_actual

    fondo = config["fondo"]
    texto = config["texto"]

    # Si el texto no contrasta con el fondo, lo ajustamos automáticamente
    r_f, g_f, b_f = [int(fondo[i:i+2], 16) for i in (1, 3, 5)]
    r_t, g_t, b_t = [int(texto[i:i+2], 16) for i in (1, 3, 5)]
    diferencia = abs(r_f - r_t) + abs(g_f - g_t) + abs(b_f - b_t)

    if diferencia < 100:
        texto = color_texto_contraste(fondo)

    estilo = ttk.Style()
    estilo.configure("Etiqueta.TLabel",
        background=fondo,
        foreground=texto,
        font=("Segoe UI", 10)
    )

