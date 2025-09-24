from tkinter import Frame, Label, Entry, Button
from dao.configuracion_sistema_dao import ConfiguracionSistemaDAO

def mostrar_configuracion_sistema(parent):
    frame = Frame(parent, bg="#f4f4f4")
    frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

    dao = ConfiguracionSistemaDAO()
    config = dao.obtener_configuracion()

    campos = {
        "RutaBackups": Entry(frame),
        "RutaExportaciones": Entry(frame),
        "TemaVisual": Entry(frame),
        "Idioma": Entry(frame),
        "ModoDesarrollador": Entry(frame),
    }

    for i, (campo, entry) in enumerate(campos.items()):
        Label(frame, text=campo, bg="#f4f4f4").grid(row=i, column=0, sticky="w")
        entry.grid(row=i, column=1, sticky="ew")
        entry.insert(0, config[campo] if config else "")

    def guardar():
        valores = {campo: entry.get() for campo, entry in campos.items()}
        dao.actualizar_configuracion(valores)

    Button(frame, text="💾 Guardar", command=guardar).grid(row=len(campos), column=0, columnspan=2, pady=10)

    return frame