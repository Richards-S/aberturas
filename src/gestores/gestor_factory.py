#🔄 Reutilización total: un solo GestorFactory para todos los formularios

#🧼 Menos código repetido

#🧠 Integración automática con validación y auditoría

#📦 Escalabilidad: agregás nuevas entidades sin tocar la lógica

from dao.dao_factory import get_dao
from gestores.gestor_entidad import GestorEntidad
from validaciones.validador_interactivo import ValidadorInteractivo

def get_gestor(tipo_entidad, formulario, reglas, errores, campos_unicos=None, usuario="sistema"):
    validador = ValidadorInteractivo(formulario=formulario, reglas=reglas, errores=errores)
    dao = get_dao(tipo_entidad)
    return GestorEntidad(formulario, dao, validador, campos_unicos=campos_unicos, usuario=usuario)