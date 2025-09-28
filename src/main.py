
from config.logging_config import configurar_logging
from config.settings import MODO_SIMULADO
from scripts.inicializador import inicializar_db
from IU.view.login_view import LoginView
from dashboard.dashboard_manager import DashboardManager
import logging
from vista_base import crear_root_con_tema, crear_selector_tema

#confirmacion de inicio de sesion
def on_login_success(usuario): 
    logging.info(f"Inicio de sesión exitoso: {usuario}")
    for widget in root.winfo_children():
        widget.destroy()
    dashboard = DashboardManager(root, usuario)
    dashboard.grid(row=0, column=0, sticky="nsew")

#inicio de la aplicacion
def main():
    global root
    configurar_logging()
    inicializar_db()
    root = crear_root_con_tema()
    dao =("mi_base.db")#aqui va la logica real a la base de datos

    crear_selector_tema(root)
    root.title("Sistema de Gestión de Aberturas")
    root.geometry("1000x700")
    root.update_idletasks()
    root.geometry("+100+100")  # Posiciona la ventana en la pantalla principal
    root.lift()
    root.attributes("-topmost", True)
    root.after(1000, lambda: root.attributes("-topmost", False))  # Lo desactiva después
    root.grid_rowconfigure(0, weight=1)
    root.grid_columnconfigure(0, weight=1)
    
    login = LoginView(master=root, conexion=dao, on_login_success=on_login_success)
    login.grid(row=0, column=0, sticky="nsew")

    print("inicio completo")
    root.mainloop()
    
if __name__ == "__main__":
    main()
