from database.db_connection import get_connection
from models.detalle_presupuesto import DetallePresupuesto
from dao.base_dao import BaseDAO

class DetallePresupuestoDAO(BaseDAO):   

    def __init__(self):
          super().__init__(DetallePresupuesto, "detalle_presupuesto", "id_detalle")
