from dao.base_dao import BaseDAO
from models.auditoria import Auditoria


class AuditoriaDAO(BaseDAO):
    def __init__(self):
        super().__init__(Auditoria, "Auditoria", "AuditoriaID")
