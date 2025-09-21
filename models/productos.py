import re

class ProductoTerminado:
	"""
	Modelo de Producto Terminado para el sistema de aberturas.
	Valida nombre, tipo, dimensiones, costos y stock.
	"""
	def __init__(self, nombre, tipo, alto, ancho, espesor, costo_produccion, precio_venta, stock_actual, linea, estado):
		self.nombre = self.validar_nombre(nombre)
		self.tipo = tipo
		self.alto = self.validar_positivo(alto, 'Alto')
		self.ancho = self.validar_positivo(ancho, 'Ancho')
		self.espesor = self.validar_positivo(espesor, 'Espesor')
		self.costo_produccion = self.validar_positivo(costo_produccion, 'Costo de producción')
		self.precio_venta = self.validar_positivo(precio_venta, 'Precio de venta')
		self.stock_actual = self.validar_positivo(stock_actual, 'Stock actual')
		self.linea = linea
		self.estado = self.validar_estado(estado)

	@staticmethod
	def validar_nombre(nombre):
		if not isinstance(nombre, str) or not nombre.strip():
			raise ValueError('El nombre es obligatorio.')
		if not re.match(r'^[A-Za-z0-9 áéíóúÁÉÍÓÚñÑ-]+$', nombre):
			raise ValueError('El nombre contiene caracteres inválidos.')
		return nombre.strip()

	@staticmethod
	def validar_positivo(valor, campo):
		try:
			v = float(valor)
		except Exception:
			raise ValueError(f'{campo} debe ser un número.')
		if v < 0:
			raise ValueError(f'{campo} debe ser positivo.')
		return v

	@staticmethod
	def validar_estado(estado):
		if estado not in ('Activo', 'Inactivo'):
			raise ValueError('El estado debe ser "Activo" o "Inactivo".')
		return estado
