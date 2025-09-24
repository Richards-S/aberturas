from dao.base_dao import BaseDAO
from models.materiales import Material

class MaterialDAO(BaseDAO):
    def __init__(self):
        super().__init__(Material, "Materiales", "MaterialID")
