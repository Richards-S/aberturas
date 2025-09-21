"""
FÓRMULAS Y CRITERIOS DE NEGOCIO

Presupuestos:
- El total estimado se calcula como la suma de los subtotales de todos los ítems (materiales y productos) del presupuesto.
- Cada ítem tiene: cantidad, precio unitario y subtotal = cantidad * precio unitario.
- El total final aplica un margen de ganancia configurable (por defecto 20%).
- Fórmula: total = suma(subtotales) * (1 + margen)
- No se permite guardar presupuestos con ítems de cantidad <= 0 o precios <= 0.

Ventas:
- Solo se puede registrar una venta si el presupuesto está aprobado y vigente.
- Antes de registrar la venta, se valida que haya stock suficiente de cada material y producto involucrado.
- Si hay stock suficiente, se descuenta automáticamente la cantidad vendida del stock de cada ítem.
- Si falta stock, la venta es rechazada y se informa el ítem faltante.
- El total de la venta debe coincidir con el total del presupuesto.

Reglas adicionales:
- No se permite stock negativo.
- Los cálculos y validaciones se realizan en los controladores y modelos correspondientes.
"""
