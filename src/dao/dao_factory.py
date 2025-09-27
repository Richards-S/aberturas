import os
import importlib


def get_dao(tipo_entidad):
    nombre_modulo = f"dao.{tipo_entidad}_dao"
    nombre_clase = f"{tipo_entidad.capitalize()}DAO"
    try:
        modulo = importlib.import_module(nombre_modulo)
        dao_cls = getattr(modulo, nombre_clase)
        return dao_cls()
    except Exception as e:
        raise ValueError(f"No se pudo cargar DAO para '{tipo_entidad}': {e}")