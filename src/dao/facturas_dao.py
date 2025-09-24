from database.db_connection import get_connection
from models.facturas import Factura
from dao.base_dao import BaseDAO


class FacturasDAO(BaseDAO):
    def __init__(self):
          super().__init__(Factura, "facturas", "id_factura")