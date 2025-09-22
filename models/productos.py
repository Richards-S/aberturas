import re

class ProductoTerminado:
	"""
	Modelo de Producto Terminado para el sistema de aberturas.
	Valida nombre, tipo, dimensiones, costos y stock.	"""
	def __init__(self, ProductoID, Nombre, Alto, Ancho, Precio, Estado):
         self.ProductoID = ProductoID
         self.Nombre = Nombre
         self.Alto = Alto
         self.Ancho = Ancho
         self.Precio = Precio
         self.Estado = Estado

