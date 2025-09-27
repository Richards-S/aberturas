# run_preview.py
import sys
import os

# Agrega src al path
SRC_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "src"))
sys.path.insert(0, SRC_PATH)

from estilos.preview import mostrar_preview

mostrar_preview()

