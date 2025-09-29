import logging
from config.logging_config import configurar_logging
from config.settings import MODO_SIMULADO
from scripts.inicializador import inicializar_db
from dashboard.dashboard_manager import DashboardManager
from IU.view.login_view import LoginView
from IU.view.theme_manager import ThemeManager
import customtkinter as ctk

# ✅ Importar lógica de tema y selector con reinicio
from config.tema_config import (
    cargar_tema_desde_ini,
    aplicar_config_personalizada,
    crear_selector_tema
)
from vista_base import aplicar_estilos_a_formulario

def on_login_success(usuario, contenedor):
    try:
        logging.info(f"Inicio de sesión exitoso: {usuario}")
        print("🟢 Login exitoso, cargando dashboard...")

        for widget in contenedor.winfo_children():
            widget.destroy()

        dashboard = DashboardManager(contenedor, usuario)
        dashboard.grid(row=0, column=0, sticky="nsew")
        ThemeManager.registrar_vista(dashboard)

    except Exception as e:
        print("💥 Error en on_login_success:", e)

def main():
    try:
        configurar_logging()
        inicializar_db()

        # ✅ Cargar tema desde .ini y aplicar colores activos
        cargar_tema_desde_ini()
        ThemeManager.cargar_tema_inicial()

        root = ctk.CTk()
        ThemeManager.aplicar_a_root(root)
        root.title("Sistema de Gestión de Aberturas")
        root.geometry("1000x700+100+100")
        root.lift()
        root.attributes("-topmost", True)
        root.after(1000, lambda: root.attributes("-topmost", False))

        root.grid_rowconfigure(1, weight=1)
        root.grid_columnconfigure(0, weight=1)

        # 🟦 Barra superior
        barra_superior = ctk.CTkFrame(root, height=50)
        barra_superior.grid(row=0, column=0, sticky="ew")
        barra_superior.grid_columnconfigure(0, weight=1)

        # ✅ Selector de tema con reinicio si cambia
        crear_selector_tema(barra_superior)

        # 🟩 Contenedor de vistas
        contenedor_vistas = ctk.CTkFrame(root)
        contenedor_vistas.grid(row=1, column=0, sticky="nsew")
        contenedor_vistas.grid_rowconfigure(0, weight=1)
        contenedor_vistas.grid_columnconfigure(0, weight=1)

        # 🧑 Login
        login = LoginView(
            master=contenedor_vistas,
            conexion="mi_base.db",
            on_login_success=lambda usuario: on_login_success(usuario, contenedor_vistas)
        )

        # ✅ Aplicar tema actual al login desde el inicio
        aplicar_config_personalizada(login)
        aplicar_estilos_a_formulario(login)

        # ✅ Registrar login para futuras actualizaciones
        ThemeManager.registrar_vista(login)

        print("🟢 Aplicación lanzada correctamente")
        root.mainloop()

    except Exception as e:
        print("💥 Error en main():", e)

if __name__ == "__main__":
    main()
