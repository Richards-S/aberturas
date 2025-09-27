from tkinter import ttk

def aplicar_estilo_check():
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("CheckEstilo.TCheckbutton",
        foreground="#e0e0e0",
        background="#1e1e1e",
        font=("Segoe UI", 10),
        indicatorcolor="#2a6bb0",
        indicatordiameter=12,
        relief="flat"
    )

