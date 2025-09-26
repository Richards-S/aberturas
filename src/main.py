import tkinter as tk
from config.logging_config import configurar_logging
from config.settings import MODO_SIMULADO
from scripts.inicializador import inicializar_db
from IU.view.login_view import LoginView
from dashboard.dashboard_manager import DashboardManager
import logging

def on_login_success(usuario): 
    logging.info(f"Inicio de sesión exitoso: {usuario}")
    for widget in root.winfo_children():
        widget.destroy()
    dashboard = Dashboard(root, usuario)
    dashboard.grid(row=0, column=0, sticky="nsew")

def main():
    global root
    configurar_logging()
    inicializar_db()

    root = tk.Tk()
    root.title("Sistema de Gestión de Aberturas")
    root.geometry("1000x700")
    root.configure(bg="#1e1e1e")
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)

    login = LoginView(master=root, layout="grid", on_success=on_login_success)
    login.grid(row=0, column=0, sticky="nsew")
    root.mainloop()

if __name__ == "__main__":
    main()
