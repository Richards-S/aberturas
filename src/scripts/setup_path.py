import sys
import os

def configurar_sys_path():
    # Detecta la carpeta raíz del proyecto (donde está main.py)
    ruta_actual = os.path.abspath(os.path.dirname(__file__))
    raiz_proyecto = os.path.abspath(os.path.join(ruta_actual, ".."))

    if raiz_proyecto not in sys.path:
        sys.path.insert(0, raiz_proyecto)