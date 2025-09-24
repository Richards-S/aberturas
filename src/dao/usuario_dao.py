from dao.base_dao import BaseDAO
from models.usuarios import Usuario

class UsuarioDAO(BaseDAO):
    def __init__(self):
        super().__init__(Usuario, "Usuarios", "UsuarioID")
