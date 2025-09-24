from dao.base_dao import BaseDAO
from models.productos import ProductoTerminado

class ProductoDAO(BaseDAO):
    def __init__(self):
        super().__init__(ProductoTerminado, "ProductosTerminados", "ProductoID")

    