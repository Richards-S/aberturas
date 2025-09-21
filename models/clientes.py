import re

class Cliente:
	"""
	Modelo de Cliente para el sistema de aberturas.
	Valida nombre, CUIT/DNI, email y estado.
	"""
	def __init__(self, nombre, cuit_dni, direccion, telefono, email, fecha_alta, estado):
		self.nombre = self.validar_nombre(nombre)
		self.cuit_dni = self.validar_cuit_dni(cuit_dni)
		self.direccion = direccion
		self.telefono = telefono
		self.email = self.validar_email(email)
		self.fecha_alta = fecha_alta
		self.estado = self.validar_estado(estado)

	@staticmethod
	def validar_nombre(nombre):
		if not isinstance(nombre, str) or not nombre.strip():
			raise ValueError('El nombre es obligatorio.')
		if not re.match(r'^[A-Za-z0-9 áéíóúÁÉÍÓÚñÑ-]+$', nombre):
			raise ValueError('El nombre contiene caracteres inválidos.')
		return nombre.strip()

	@staticmethod
	def validar_cuit_dni(cuit_dni):
		if not isinstance(cuit_dni, str) or not cuit_dni.strip():
			raise ValueError('El CUIT/DNI es obligatorio.')
		# Permite CUIT (11 dígitos) o DNI (7-8 dígitos)
		if not re.match(r'^(\d{7,8}|\d{11})$', cuit_dni):
			raise ValueError('El CUIT/DNI debe ser 7, 8 u 11 dígitos.')
		return cuit_dni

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
