from gestion_acceso.acceso import Acceso

class RecuperarController:
    def __init__(self, conexion):
        self.acceso = Acceso(conexion)

    def enviar_codigo(self, email, mostrar_mensaje=None):
        email = email.strip()
        if not email:
            if mostrar_mensaje:
                mostrar_mensaje("⚠️ Ingresá tu email", "orange")
            return False

        if self.acceso.recuperar_contrasena(email):
            if mostrar_mensaje:
                mostrar_mensaje("📧 Código enviado al email", "green")
            return True
        else:
            if mostrar_mensaje:
                mostrar_mensaje("❌ Email no registrado", "red")
            return False

