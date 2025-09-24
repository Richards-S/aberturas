from dao.cliente_dao import ClienteDAO 
from dao.facturas_dao import FacturasDAO
from dao.material_dao import MaterialDAO
from dao.ventas_dao import VentasDAO
from dao.auditoria_dao import AuditoriaDAO
from dao.detalle_presupuesto_dao import DetallePresupuestoDAO
from dao.base_dao import BaseDAO
from dao.proveedor_dao import ProveedorDAO
from dao.presupuesto_dao import PresupuestoDAO
from dao.usuario_dao import UsuarioDAO
from dao.configuracion_sistema_dao import ConfiguracionDAO



DAO_MAP = {
                "Usuarios": UsuarioDAO(),
                "Clientes": ClienteDAO(),
                "Facturas": FacturasDAO(),
                "Materiales": MaterialDAO(),
                "Ventas": VentasDAO(), 
                "Auditoria": AuditoriaDAO(),
                "Presupuestos": PresupuestoDAO(),
                "DetallePresupuesto": DetallePresupuestoDAO(),
                "Base": BaseDAO(),
                "Proveedor": ProveedorDAO(),
                "Configuracion":  ConfiguracionDAO()         
            }

class DaoMapDAO:
    def __init__(self):
        pass
