from dao.base_dao import BaseDAO
from models.ventas import Venta


class VentasDAO(BaseDAO):
    def __init__(self):
        super().__init__(Venta, "Ventas", "VentaID")
