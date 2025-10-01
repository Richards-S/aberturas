import logging
from config.logging_config import configurar_logging
from dashboard.dashboard_manager import DashboardManager
from theme_manager import ThemeManager
from database.db_init import crear_tablas
from generadores.generador_estructura import ejecutar_generador
import customtkinter as ctk

# ✅ Importar lógica de tema y selector con reinicio
from config.tema_config import (
    cargar_tema_desde_ini,
    crear_selector_tema
)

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

        # 🧱 Paso 1: Crear tablas si no existen
        crear_tablas()
        print("🧱 Ejecutando crear_tablas()...")

        # 🧠 Paso 2: Generar estructura a partir de las tablas
        ejecutar_generador()
        print("🧠 Ejecutando generador...")

        # 🎨 Paso 3: Cargar tema visual
        cargar_tema_desde_ini()
        ThemeManager.cargar_tema_inicial()

        # 🖥️ Paso 4: Inicializar interfaz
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
        crear_selector_tema(barra_superior)

        # 🟩 Contenedor de vistas
        contenedor_vistas = ctk.CTkFrame(root)
        contenedor_vistas.grid(row=1, column=0, sticky="nsew")
        contenedor_vistas.grid_rowconfigure(0, weight=1)
        contenedor_vistas.grid_columnconfigure(0, weight=1)

        # 🔐 Vista de acceso
        from IU.access_manager import AccessManager
        AccessManager(
            master=contenedor_vistas,
            conexion="DB_PATH",  # ⚠️ Error 2
            on_login_success=lambda usuario: on_login_success(usuario, contenedor_vistas)
        )

        print("🟢 Aplicación lanzada correctamente")
        root.mainloop()

    except Exception as e:
        print("💥 Error en main():", e)
if __name__ == "__main__":
    main()

