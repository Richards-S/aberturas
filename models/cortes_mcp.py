class CorteMCP:
    """
    Modelo de Corte MCP para el sistema de aberturas.
    Valida presupuesto, producto, material, largo, ángulo, cantidad, margen, costo unitario, usuario, tipo de cambio, fecha, estado y observaciones.
    """

    def __init__(
        self,
        presupuesto_id,
        producto_id,
        material_id,
        largo,
        angulo,
        cantidad,
        margen,
        costo_unitario,
        usuario_id,
        tipo_cambio,
        fecha_calculo,
        estado,
        observaciones,
    ):
        self.presupuesto_id = presupuesto_id
        self.producto_id = producto_id
        self.material_id = material_id
        self.largo = self.validar_positivo(largo, "Largo")
        self.angulo = self.validar_positivo(angulo, "Ángulo")
        self.cantidad = self.validar_positivo(cantidad, "Cantidad")
        self.margen = self.validar_positivo(margen, "Margen")
        self.costo_unitario = self.validar_positivo(costo_unitario, "Costo unitario")
        self.usuario_id = usuario_id
        self.tipo_cambio = tipo_cambio
        self.fecha_calculo = fecha_calculo
        self.estado = estado
        self.observaciones = observaciones

    @staticmethod
    def validar_positivo(valor, campo):
        try:
            v = float(valor)
        except Exception:
            raise ValueError(f"{campo} debe ser un número.")
        if v < 0:
            raise ValueError(f"{campo} debe ser positivo.")
        return v
