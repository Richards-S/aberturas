import tkinter as tk
from views.login_view import LoginView
from views.dashboard_view import Dashboard

import os
import sys
def inicializar_db():
    # Ejecuta todos los scripts de creación de tablas si es necesario
    from database.db_init import crear_tablas
    crear_tablas()
    # Crear usuario admin si no existe
    from scripts.crear_admin import crear_usuario_admin
    crear_usuario_admin()




if __name__ == "__main__":
    inicializar_db()
    root = tk.Tk()
    root.title("Sistema de Gestión de Aberturas")
    root.geometry("1000x700")
    def on_login_success(usuario):
        for widget in root.winfo_children():
            widget.destroy()
        Dashboard(root, usuario=usuario).pack(fill="both", expand=True)
    LoginView(root, on_login_success=on_login_success).pack(fill="both", expand=True)
    root.mainloop()

