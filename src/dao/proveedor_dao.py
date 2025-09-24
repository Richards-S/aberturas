from dao.base_dao import BaseDAO
from models.proveedores import Proveedor


class ProveedorDAO(BaseDAO):
    def __init__(self):
        super().__init__(Proveedor, "Proveedores", "ProveedorID")

    


