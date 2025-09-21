import re

class Proveedor:
	"""
	Modelo de Proveedor para el sistema de aberturas.
	Valida nombre, CUIT, email y estado.
	"""
	def __init__(self, nombre, cuit, direccion, telefono, email, estado):
		self.nombre = self.validar_nombre(nombre)
		self.cuit = self.validar_cuit(cuit)
		self.direccion = direccion
		self.telefono = telefono
		self.email = self.validar_email(email)
		self.estado = self.validar_estado(estado)

	@staticmethod
	def validar_nombre(nombre):
		if not isinstance(nombre, str) or not nombre.strip():
			raise ValueError('El nombre es obligatorio.')
		if not re.match(r'^[A-Za-z0-9 áéíóúÁÉÍÓÚñÑ-]+$', nombre):
			raise ValueError('El nombre contiene caracteres inválidos.')
		return nombre.strip()

	@staticmethod
	def validar_cuit(cuit):
		if not isinstance(cuit, str) or not cuit.strip():
			raise ValueError('El CUIT es obligatorio.')
		if not re.match(r'^\d{11}$', cuit):
			raise ValueError('El CUIT debe tener 11 dígitos.')
		return cuit

	@staticmethod
	def validar_email(email):
		if not email:
			return None
		if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
			raise ValueError('El email no es válido.')
		return email

	@staticmethod
	def validar_estado(estado):
		if estado not in ('Activo', 'Inactivo'):
			raise ValueError('El estado debe ser "Activo" o "Inactivo".')
		return estado
