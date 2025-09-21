import re

class Material:
	"""
	Modelo de Material para el sistema de aberturas.
	Valida código, nombre, precios y stock.
	"""
	def __init__(self, codigo, nombre, descripcion, unidad_medida, stock_actual, stock_minimo, precio_actual, proveedor_id, imagen_perfil, estado):
		self.codigo = self.validar_codigo(codigo)
		self.nombre = self.validar_nombre(nombre)
		self.descripcion = descripcion
		self.unidad_medida = unidad_medida
		self.stock_actual = self.validar_positivo(stock_actual, 'Stock actual')
		self.stock_minimo = self.validar_positivo(stock_minimo, 'Stock mínimo')
		self.precio_actual = self.validar_positivo(precio_actual, 'Precio actual')
		self.proveedor_id = proveedor_id
		self.imagen_perfil = imagen_perfil
		self.estado = estado

	@staticmethod
	def validar_codigo(codigo):
		"""Valida que el código sea alfanumérico de 6 caracteres exactos."""
		if not isinstance(codigo, str) or not re.match(r'^[A-Za-z0-9]{6}$', codigo):
			raise ValueError('El código debe ser alfanumérico de 6 caracteres.')
		return codigo

	@staticmethod
	def validar_nombre(nombre):
		"""Valida que el nombre no esté vacío y solo contenga letras, números y espacios."""
		if not isinstance(nombre, str) or not nombre.strip():
			raise ValueError('El nombre es obligatorio.')
		if not re.match(r'^[A-Za-z0-9 áéíóúÁÉÍÓÚñÑ-]+$', nombre):
			raise ValueError('El nombre contiene caracteres inválidos.')
		return nombre.strip()

	@staticmethod
	def validar_positivo(valor, campo):
		"""Valida que un valor sea numérico y positivo."""
		try:
			v = float(valor)
		except Exception:
			raise ValueError(f'{campo} debe ser un número.')
		if v < 0:
			raise ValueError(f'{campo} debe ser positivo.')
		return v
