class DetallePresupuesto:
    def __init__(
        self,
        DetalleID,
        PresupuestoID,
        TipoItem,
        ItemID,
        Cantidad,
        PrecioUnitario,
        Subtotal,
    ):
        self.DetalleID = DetalleID
        self.PresupuestoID = PresupuestoID
        self.TipoItem = TipoItem
        self.ItemID = ItemID
        self.Cantidad = Cantidad
        self.PrecioUnitario = PrecioUnitario
        self.Subtotal = Subtotal
