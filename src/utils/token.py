import random
import string

def generar_token(longitud=6):
    return ''.join(random.choices(string.digits, k=longitud))

def enviar_token(email, token):
    print(f"📧 Enviando token a {email}: {token}")
    # Aquí podrías integrar SMTP o mostrar en pantalla

