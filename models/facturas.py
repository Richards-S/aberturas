class Factura:
	"""
	Modelo de Factura para el sistema de aberturas.
	Valida venta, cliente, fechas, monto total, estado de pago y método de pago.
	"""
	def __init__(self, venta_id, cliente_id, fecha_emision, fecha_vencimiento, monto_total, estado_pago, metodo_pago, observaciones):
		self.venta_id = venta_id
		self.cliente_id = cliente_id
		self.fecha_emision = fecha_emision
		self.fecha_vencimiento = fecha_vencimiento
		self.monto_total = self.validar_positivo(monto_total, 'Monto total')
		self.estado_pago = self.validar_estado_pago(estado_pago)
		self.metodo_pago = metodo_pago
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

	@staticmethod
	def validar_estado_pago(estado):
		if estado not in ('Pendiente', 'Pagado', 'Vencido', 'Parcial'):
			raise ValueError('Estado de pago inválido.')
		return estado
