import re


class Cliente:
    def __init__(self, ClienteID, Nombre, CUIT_DNI, Estado, FechaAlta):
        self.ClienteID = ClienteID
        self.Nombre = Nombre
        self.CUIT_DNI = CUIT_DNI
        self.Estado = Estado
        self.FechaAlta = FechaAlta
