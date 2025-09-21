class Venta:
	"""
	Modelo de Venta para el sistema de aberturas.
	Valida presupuesto, fecha, total, usuario y observaciones.
	"""
	def __init__(self, presupuesto_id, fecha, total, usuario_id, observaciones):
		self.presupuesto_id = presupuesto_id
		self.fecha = fecha
		self.total = self.validar_positivo(total, 'Total')
		self.usuario_id = usuario_id
		self.observaciones = observaciones

	@staticmethod
	def validar_positivo(valor, campo):
		try:
			v = float(valor)
		except Exception:
			raise ValueError(f'{campo} debe ser un número.')
		if v < 0:
			raise ValueError(f'{campo} debe ser positivo.')
		return v
