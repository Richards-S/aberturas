import re
import logging
from datetime import datetime
import tkinter as tk

class Validador:
    # 📧 Email
    @staticmethod
    def es_email_valido(email):
        patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        return re.match(patron, email) is not None

    # 🔒 Contraseña (mínimo 6 caracteres, al menos una letra y un número)
    @staticmethod
    def es_contrasena_valida(contrasena):
        return len(contrasena) >= 6 and re.search(r"[A-Za-z]", contrasena) and re.search(r"\d", contrasena)

    # 🔤 Solo letras
    @staticmethod
    def es_solo_letras(texto):
        return texto.replace(" ", "").isalpha()

    # 🔢 Solo números enteros
    @staticmethod
    def es_solo_numeros(texto):
        return texto.isdigit()

    # 📏 Medida en metros lineales (ej. "2.5", "3.00")
    @staticmethod
    def es_metro_lineal_valido(valor):
        try:
            return float(valor) > 0
        except ValueError:
            return False

    # 📐 Medida en metros cuadrados (ej. "1.75", "0.95")
    @staticmethod
    def es_metro_cuadrado_valido(valor):
        try:
            return float(valor) > 0
        except ValueError:
            return False

    # 📅 Fecha válida en formato DD/MM/AAAA
    @staticmethod
    def es_fecha_valida(fecha):
        try:
            datetime.strptime(fecha, "%d/%m/%Y")
            return True
        except ValueError:
            return False

    # 🆔 CUIT válido (11 dígitos y formato correcto)
    @staticmethod
    def es_cuit_valido(cuit):
        return re.match(r"^\d{2}-\d{8}-\d$", cuit) is not None

    # 🆔 DNI válido (7 u 8 dígitos)
    @staticmethod
    def es_dni_valido(dni):
        return dni.isdigit() and 7 <= len(dni) <= 8

    # 🚫 Campo vacío
    @staticmethod
    def esta_vacio(texto):
        return texto.strip() == ""

    # ✅ Booleano desde string
    @staticmethod
    def es_booleano_valido(valor):
        return valor.lower() in ["true", "false", "1", "0", "sí", "no"]

    # 🎨 Marcar error visual
    @staticmethod
    def marcar_error(entry_widget):
        entry_widget.config(bg="#ffcccc")

    @staticmethod
    def limpiar_error(entry_widget):
        entry_widget.config(bg="#232946")  # o el color original

    # 🧠 Validación condicional (ej. si tipo == "Vidrio", validar espesor)
    @staticmethod
    def validar_condicional(campo, valor, condicion, regla):
        if condicion:
            return regla(valor)
        return True

class ValidadorInteractivo:
    def __init__(self, reglas=None, errores=None):
        self.reglas = reglas or {}
        self.errores = errores or {}
        self.tooltips = {}
        self.errores_detectados = {}

    # 🎨 Visual
    def marcar_error(self, widget):
        widget.config(bg="#ffcccc")

    def limpiar_error(self, widget):
        widget.config(bg="#232946")



    # 🧾 Mensaje personalizado
    def mostrar_error(self, label, mensaje):
        if label:
            label.config(text=mensaje)

    def limpiar_mensaje(self, label):
        if label:
            label.config(text="")


    # 💬 Tooltip
    def agregar_tooltip(self, widget, texto):
        class Tooltip:
            def __init__(self, widget, texto):
                self.widget = widget
                self.texto = texto
                self.tipwindow = None
                widget.bind("<Enter>", self.mostrar)
                widget.bind("<Leave>", self.ocultar)

            def mostrar(self, event=None):
                if self.tipwindow or not self.texto:
                    return
                x, y, _, _ = self.widget.bbox("insert")
                x += self.widget.winfo_rootx() + 25
                y += self.widget.winfo_rooty() + 20
                self.tipwindow = tw = tk.Toplevel(self.widget)
                tw.wm_overrideredirect(True)
                tw.wm_geometry(f"+{x}+{y}")
                label = tk.Label(tw, text=self.texto, background="#f5f6fa", relief="solid", borderwidth=1,font=("Segoe UI", 10), fg="#2d3436")
                label.pack()

            def ocultar(self, event=None):
                if self.tipwindow:
                    self.tipwindow.destroy()
                    self.tipwindow = None

        self.tooltips[widget] = Tooltip(widget, texto)

    # 🪵 Logging
    def registrar_error(self, campo, valor):
        logging.warning(f"[VALIDACIÓN] Campo '{campo}' inválido: '{valor}'")

    # ⌨️ Validación en tiempo real
    def validar_en_tiempo_real(self, widget, tipo):
        def validador(valor):
            regla = self.obtener_regla(tipo)
            return regla(valor) or valor == ""

        # 🔧 Usamos el widget directamente para registrar la función
        widget.register = widget.register if hasattr(widget, "register") else widget.master.register
        widget.config(validate="key", validatecommand=(widget.register(validador), "%P"))

    # ⚙️ Validación completa
    def validar_formulario(self, campos, widgets=None, labels=None):
        errores = {}
        for campo, valor in campos.items():
            regla = self.reglas.get(campo)
            mensaje = self.errores.get(campo, f"Campo '{campo}' inválido")
            widget = widgets.get(campo) if widgets else None
            label = labels.get(campo) if labels else None

            if regla and not regla(valor):
                errores[campo] = mensaje
                if widget: self.marcar_error(widget)
                if label: self.mostrar_error(label, mensaje)
                self.registrar_error(campo, valor)
            else:
                if widget: self.limpiar_error(widget)
                if label: self.limpiar_mensaje(label)

        self.errores_detectados = errores
        return errores



    # 🔍 Reglas disponibles
    def obtener_regla(self, tipo):
        return {
            "email": lambda v: re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", v),
            "contrasena": lambda v: len(v) >= 6 and re.search(r"[A-Za-z]", v) and re.search(r"\d", v),
            "letras": lambda v: v.replace(" ", "").isalpha(),
            "numeros": lambda v: v.isdigit(),
            "metro_lineal": lambda v: ValidadorInteractivo._float_pos(v),
            "metro_cuadrado": lambda v: ValidadorInteractivo._float_pos(v),
            "fecha": lambda v: ValidadorInteractivo._fecha_valida(v),
            "cuit": lambda v: re.match(r"^\d{2}-\d{8}-\d$", v),
            "dni": lambda v: v.isdigit() and 7 <= len(v) <= 8,
            "booleano": lambda v: v.lower() in ["true", "false", "1", "0", "sí", "no"]
        }.get(tipo, lambda v: True)

    @staticmethod
    def _float_pos(valor):
        try:
            return float(valor) > 0
        except ValueError:
            return False

    @staticmethod
    def _fecha_valida(fecha):
        try:
            datetime.strptime(fecha, "%d/%m/%Y")
            return True
        except ValueError:
            return False
        
    def activar_limpieza_en_tiempo_real(self, widget, label):
        if widget and label:
            widget.bind("<Key>", lambda e: self.limpiar_mensaje(label))


    def mostrar_errores(self, labels):
        for campo, mensaje in self.errores_detectados.items():
            label = labels.get(campo)
            if label:
                self.mostrar_error(label, mensaje)






        