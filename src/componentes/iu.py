from tkinter import ttk

def crear_label(frame, texto, fila, columna, **kwargs):
    return ttk.Label(frame, text=texto, style="Estilo.TLabel").grid(row=fila, column=columna, sticky="w", **kwargs)

def crear_entry(frame, variable, fila, columna, **kwargs):
    entry = ttk.Entry(frame, textvariable=variable, style="Estilo.TEntry")
    entry.grid(row=fila, column=columna, sticky="ew", **kwargs)
    return entry

def crear_combobox(frame, variable, valores, fila, columna, **kwargs):
    combo = ttk.Combobox(frame, textvariable=variable, values=valores, style="Estilo.TCombobox", state="readonly")
    combo.grid(row=fila, column=columna, sticky="ew", **kwargs)
    return combo

def crear_boton(frame, texto, comando, fila, columna, **kwargs):
    return ttk.Button(frame, text=texto, command=comando, style="Estilo.TButton").grid(row=fila, column=columna, sticky="ew", **kwargs)

def crear_check(frame, texto, variable, fila, columna, **kwargs):
    return ttk.Checkbutton(frame, text=texto, variable=variable, style="Estilo.TCheckbutton").grid(row=fila, column=columna, sticky="w", **kwargs)

