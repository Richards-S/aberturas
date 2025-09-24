from dao.base_dao import BaseDAO
from models.clientes import Cliente


class ClienteDAO(BaseDAO):
    def __init__(self):
        super().__init__(Cliente, "clientes", "id_cliente")
    