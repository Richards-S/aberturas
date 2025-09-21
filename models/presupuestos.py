class Presupuesto:
	@staticmethod
	def calcular_total(presupuesto_id, margen=0.2):
		"""
		Calcula el total estimado de un presupuesto sumando los subtotales de sus ítems y aplicando margen de ganancia.
		margen: porcentaje de ganancia (ej: 0.2 = 20%)
		"""
		from controllers.detalle_presupuesto_controller import listar_detalles_por_presupuesto
		detalles = listar_detalles_por_presupuesto(presupuesto_id)
		subtotal = sum(float(d['Subtotal']) for d in detalles)
		total = subtotal * (1 + margen)
		return round(total, 2)
	"""
	Modelo de Presupuesto para el sistema de aberturas.
	Valida cliente, usuario, fechas, estado y total estimado.
	"""
	def __init__(self, cliente_id, usuario_id, fecha_creacion, fecha_vencimiento, estado, total_estimado, observaciones):
		self.cliente_id = cliente_id
		self.usuario_id = usuario_id
		self.fecha_creacion = fecha_creacion
		self.fecha_vencimiento = fecha_vencimiento
		self.estado = self.validar_estado(estado)
		self.total_estimado = self.validar_positivo(total_estimado, 'Total estimado')
		self.observaciones = observaciones

	@staticmethod
	def validar_estado(estado):
		if estado not in ('Pendiente', 'Aprobado', 'Rechazado', 'Vencido'):
			raise ValueError('Estado de presupuesto inválido.')
		return estado

	@staticmethod
	def validar_positivo(valor, campo):
		try:
			v = float(valor)
		except Exception:
			raise ValueError(f'{campo} debe ser un número.')
		if v < 0:
			raise ValueError(f'{campo} debe ser positivo.')
		return v
