from tkinter import ttk


def aplicar_estilo_boton(config):
    estilo = ttk.Style()
    estilo.configure("BotonAzul.TButton",
        foreground=config["texto"],
        background=config["boton"],
        borderwidth=0,
        relief="flat",
        padding=6
    )
    estilo.map("BotonAzul.TButton",
        background=[("active", config["entrada"]), ("disabled", "#3a3a3a")],
        foreground=[("disabled", "#888888")]
    )

