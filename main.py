import tkinter as tk
import logging
from views.login_view import LoginView
from views.dashboard_view import Dashboard

def inicializar_db():
    # Ejecuta todos los scripts de creación de tablas si es necesario
    from database.db_init import crear_tablas

    crear_tablas()
    # Crear usuario admin si no existe
    from scripts.crear_admin import crear_usuario_admin

# Configurar logging
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
       
def on_login_success(usuario):
    logging.info(f"Inicio de sesión exitoso: {usuario}")


    # Limpiar vista anterior
    for widget in root.winfo_children():
        widget.destroy()

    # Cargar el Dashboard
    dashboard = Dashboard(root, usuario)
    dashboard.grid(row=0, column=0, sticky="nsew")



def main():
    global root
    root = tk.Tk()
    root.title("Sistema de Gestión de Aberturas")
    root.geometry("1000x700")
    root.configure(bg="#1e1e1e")
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)

    # Vista inicial: Login
    login = LoginView(master=root, layout="grid", on_success=on_login_success)
    login.grid(row=0, column=0, sticky="nsew")
    root.mainloop()
    
if __name__ == "__main__":
    main()
