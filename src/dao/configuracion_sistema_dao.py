from dao.base_dao import BaseDAO

class ConfiguracionDAO(BaseDAO):
    def __init__(self):
        super().__init__("ConfiguracionSistema", "id_config", "configuracion_sistema")

    def obtener_configuracion(self):
        resultado = self.select_all()
        return resultado[0] if resultado else None

    def actualizar_configuracion(self, campos_valores):
        config = self.obtener_configuracion()
        if config:
            self.update(config["SistemaID"], campos_valores)