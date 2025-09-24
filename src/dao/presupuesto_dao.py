from dao.base_dao import BaseDAO
from models.presupuestos import Presupuesto

class PresupuestoDAO(BaseDAO):
    def __init__(self):
        super().__init__(Presupuesto, "Presupuestos", "PresupuestoID")

   