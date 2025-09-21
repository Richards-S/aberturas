class DetallePresupuesto:
    """
    Modelo de Detalle de Presupuesto: representa un ítem (material o producto) dentro de un presupuesto.
    """
    def __init__(self, presupuesto_id, tipo_item, item_id, cantidad, precio_unitario):
        self.presupuesto_id = presupuesto_id
        self.tipo_item = self.validar_tipo(tipo_item)
        self.item_id = item_id
        self.cantidad = self.validar_positivo(cantidad, 'Cantidad')
        self.precio_unitario = self.validar_positivo(precio_unitario, 'Precio unitario')
        self.subtotal = self.cantidad * self.precio_unitario

    @staticmethod
    def validar_tipo(tipo):
        if tipo not in ('material', 'producto'):
            raise ValueError('Tipo de ítem debe ser material o producto')
        return tipo

    @staticmethod
    def validar_positivo(valor, campo):
        try:
            v = float(valor)
        except Exception:
            raise ValueError(f'{campo} debe ser un número.')
        if v <= 0:
            raise ValueError(f'{campo} debe ser mayor a cero.')
        return v
