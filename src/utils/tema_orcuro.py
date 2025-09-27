import tkinter as tk
from tkinter import ttk


#tema oscuro para interfaces
def aplicar_tema_oscuro(root):
    root.tk.call("source", "src/estilos/azure-dark.tcl")
    style = ttk.Style(root)
    style.theme_use("azure-dark")

