def obtener_contraste_para_fondo(hex_color):
    r, g, b = [int(hex_color[i:i+2], 16) for i in (1, 3, 5)]
    luminancia = (0.299*r + 0.587*g + 0.114*b)
    return "#ffffff" if luminancia < 128 else "#000000"

