import os
import datetime

# registrar_log: Registra un mensaje en un archivo de log con la fecha y hora actuales.
def registrar_log(mensaje, archivo="logs/auditoria.log"):
    fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    os.makedirs(os.path.dirname(archivo), exist_ok=True)
    with open(archivo, "a", encoding="utf-8") as f:
        f.write(f"[{fecha}] {mensaje}\n")

# es_monto_valido: Verifica si el monto es un número positivo.
def es_monto_valido(monto):
    return isinstance(monto, (int, float)) and monto > 0

# es_fecha_valida: Verifica si la fecha está en formato YYYY-MM-DD y es una fecha válida.
def es_estado_valido(estado):
    return estado in ["✅", "🔧", "❌"]

# color_estado: Devuelve un color asociado a un estado dado.
def color_estado(estado):
    return {
        "✅": "#4CAF50",
        "🔧": "#FFC107",
        "❌": "#F44336"
    }.get(estado, "#9E9E9E")

# contar_lineas_archivo: Cuenta el número de líneas en un archivo dado.
def contar_lineas_archivo(ruta):
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            return sum(1 for _ in f)
    except Exception as e:
        registrar_log(f"Error al contar líneas en {ruta}: {e}")
        return 0