import re

class Usuario:
	"""
	Modelo de Usuario para el sistema de aberturas.
	Valida nombre, apellido, email, rol, estado y password hash.
	"""
	def __init__(self, nombre, apellido, email, telefono, rol, estado, password_hash, salt, fecha_creacion, ultimo_acceso, intentos_fallidos=0, bloqueado_hasta=None):
		self.nombre = self.validar_nombre(nombre)
		self.apellido = self.validar_nombre(apellido)
		self.email = self.validar_email(email)
		self.telefono = telefono
		self.rol = self.validar_rol(rol)
		self.estado = self.validar_estado(estado)
		self.password_hash = password_hash
		self.salt = salt
		self.fecha_creacion = fecha_creacion
		self.ultimo_acceso = ultimo_acceso
		self.intentos_fallidos = intentos_fallidos
		self.bloqueado_hasta = bloqueado_hasta

	@staticmethod
	def validar_nombre(nombre):
		if not isinstance(nombre, str) or not nombre.strip():
			raise ValueError('El nombre y apellido son obligatorios.')
		if not re.match(r'^[A-Za-z áéíóúÁÉÍÓÚñÑ-]+$', nombre):
			raise ValueError('El nombre o apellido contiene caracteres inválidos.')
		return nombre.strip()

	@staticmethod
	def validar_email(email):
		if not isinstance(email, str) or not email.strip():
			raise ValueError('El email es obligatorio.')
		if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
			raise ValueError('El email no es válido.')
		return email

	@staticmethod
	def validar_rol(rol):
		if rol not in ('Administrador', 'Vendedor', 'Operario'):
			raise ValueError('Rol inválido.')
		return rol

	@staticmethod
	def validar_estado(estado):
		if estado not in ('Activo', 'Inactivo', 'Bloqueado'):
			raise ValueError('Estado inválido.')
		return estado
