import re


class Material:

    def __init__(self, MaterialID, CodigoMaterial, Nombre, ProveedorID, Precio, Estado):
        self.MaterialID = MaterialID
        self.CodigoMaterial = CodigoMaterial
        self.Nombre = Nombre
        self.ProveedorID = ProveedorID
        self.Precio = Precio
        self.Estado = Estado
