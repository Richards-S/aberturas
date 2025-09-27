
from estilos.botones_estilos import aplicar_estilo_boton
from estilos.etiquetas_estilos import aplicar_estilo_etiqueta
from config.tema_config import config_actual

def aplicar_todos_los_estilos(config):
    aplicar_estilo_boton(config)
    aplicar_estilo_etiqueta(config)


