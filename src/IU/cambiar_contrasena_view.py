from gestion_acceso.acceso import Acceso
from validaciones.validador_interactivo import Validador

class CambioController:
    def __init__(self, conexion):
        self.acceso = Acceso(conexion)

    def cambiar_contrasena(self, email, token, nueva, confirmar, mostrar_mensaje=None):
        if not email or not token or not nueva or not confirmar:
            if mostrar_mensaje:
                mostrar_mensaje("⚠️ Completá todos los campos", "orange")
            return False

        if nueva != confirmar:
            if mostrar_mensaje:
                mostrar_mensaje("❌ Las contraseñas no coinciden", "red")
            return False

        if not Validador.es_contrasena_valida(nueva):
            if mostrar_mensaje:
                mostrar_mensaje("⚠️ La contraseña debe tener al menos 6 caracteres, una letra y un número", "orange")
            return False

        actualizado = self.acceso.actualizar_contrasena(email, token, nueva)
        if actualizado:
            if mostrar_mensaje:
                mostrar_mensaje("✅ Contraseña actualizada correctamente", "green")
            return True
        
        else:
            if mostrar_mensaje:
                mostrar_mensaje("❌ Token inválido o email incorrecto", "red")
            return False



