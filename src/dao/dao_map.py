"""



DAO_MAP = {
                "Usuarios": UsuarioDAO(),
                "Clientes": ClienteDAO(),
                "Facturas": FacturasDAO(),
                "Materiales": MaterialDAO(),
                "Ventas": VentasDAO(), 
                "Auditoria": AuditoriaDAO(),
                "Presupuestos": PresupuestoDAO(),
                "DetallePresupuesto": DetallePresupuestoDAO(),
                "Proveedor": ProveedorDAO(),
                "Configuracion":  ConfiguracionDAO()         
            }

class DaoMapDAO:
    def __init__(self):
        pass
"""