
from tkinter import ttk

#aplica estilos a los checkbutton
def aplicar_estilo_check():
    style = ttk.Style()
    style.configure("CheckEstilo.TCheckbutton", foreground="white", font=("Segoe UI", 10))

#funcion que devuelve widget
def crear_check(frame, texto, variable, fila, columna, **grid_opts):
    aplicar_estilo_check()
    check = ttk.Checkbutton(frame, text=texto, variable=variable, style="CheckEstilo.TCheckbutton")
    check.grid(row=fila, column=columna, **grid_opts)
    return check


