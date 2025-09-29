import customtkinter as ctk
from config.tema_config import aplicar_config_personalizada
from vista_base import aplicar_estilos_a_formulario


from config.tema_config import (
    config_actual,
    aplicar_tema_personalizado,
    guardar_tema_en_ini,
    cargar_tema_desde_ini,
    aplicar_config_personalizada
)
from vista_base import aplicar_estilos_a_formulario
class ThemeManager:
    _vistas_registradas = []

    @classmethod
    def cargar_tema_inicial(cls):
        tema = cargar_tema_desde_ini()
        aplicar_tema_personalizado(tema)

    @classmethod
    def aplicar_a_root(cls, root):
        aplicar_config_personalizada(root)

    @classmethod
    def registrar_vista(cls, vista):
        cls._vistas_registradas.append(vista)
        aplicar_estilos_a_formulario(vista)

    @classmethod
    def cambiar_tema(cls, nuevo_tema):
        from config.tema_config import (
            aplicar_tema_personalizado,
            guardar_tema_en_ini,
            aplicar_config_personalizada
        )
        from vista_base import aplicar_estilos_a_formulario

        aplicar_tema_personalizado(nuevo_tema)
        guardar_tema_en_ini(nuevo_tema)

        for vista in cls._vistas_registradas:
            aplicar_config_personalizada(vista)
            aplicar_estilos_a_formulario(vista)

    @classmethod
    def crear_selector_tema(cls, master):
        combo = ctk.CTkComboBox(master, values=["oscuro", "claro", "profesional"])
        combo.set(config_actual.get("nombre", "claro"))

        def cambiar(event=None):
            nuevo_tema = combo.get()

            from config.tema_config import (
                aplicar_tema_personalizado,
                guardar_tema_en_ini,
                aplicar_config_personalizada
            )
            from vista_base import aplicar_estilos_a_formulario

            # ✅ Primero actualizamos los colores activos
            aplicar_tema_personalizado(nuevo_tema)

            # ✅ Luego guardamos el nuevo tema en el .ini
            guardar_tema_en_ini(nuevo_tema)

            # ✅ Aplicamos estilos al contenedor del selector
            aplicar_config_personalizada(master)
            aplicar_estilos_a_formulario(master)

            # ✅ Aplicamos estilos a todas las vistas registradas
            ThemeManager.aplicar_tema_a_todas()

            # ✅ Reflejamos el cambio en el combo
            combo.set(nuevo_tema)

        combo.bind("<<ComboboxSelected>>", cambiar)
        combo.grid(row=0, column=0, padx=10, pady=10)
        return combo

    @classmethod
    def aplicar_tema_a_todas(cls):
        from vista_base import aplicar_estilos_a_formulario
        from config.tema_config import aplicar_config_personalizada

        print("🧩 Aplicando tema a vistas registradas...")
        for vista in cls._vistas_registradas:
            print("🎯 Vista:", type(vista).__name__)
            aplicar_config_personalizada(vista)
            aplicar_estilos_a_formulario(vista)


