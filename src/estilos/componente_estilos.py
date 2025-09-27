from tkinter import ttk

#aplicamos estilos generales

def aplicar_estilos_generales():
    style = ttk.Style()
    style.configure("Estilo.TLabel", foreground="white", font=("Segoe UI", 10))
    style.configure("Estilo.TButton", foreground="white", background="#444", font=("Segoe UI", 10, "bold"))
    style.configure("Estilo.TEntry", foreground="white", fieldbackground="#222", font=("Segoe UI", 10))
    style.configure("Estilo.TCombobox", foreground="white", fieldbackground="#222", font=("Segoe UI", 10))
    style.configure("Estilo.TCheckbutton", foreground="white", font=("Segoe UI", 10))

