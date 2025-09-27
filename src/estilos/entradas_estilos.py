from tkinter import ttk

def aplicar_estilo_entrada():
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Entrada.TEntry",
        foreground="#ffffff",
        fieldbackground="#2b2b2b",
        background="#2b2b2b",
        borderwidth=2,
        relief="flat",
        font=("Segoe UI", 10)
    )

