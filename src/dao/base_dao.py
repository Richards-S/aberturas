from database.db_connection import get_connection
from datetime import datetime


class BaseDAO:
    
    # Constructor genérico
    def __init__(self, modelo_cls, tabla, id_campo):
        self.modelo_cls = modelo_cls
        self.tabla = tabla
        self.id_campo = id_campo
        self.conexion = get_connection()
    
    # Nuevo método para crear un registro   
    def insertar(self, objeto):
        campos = [attr for attr in vars(objeto) if attr != self.id_campo]
        valores = [getattr(objeto, campo) for campo in campos]
        sql = f"INSERT INTO {self.tabla} ({', '.join(campos)}) VALUES ({', '.join(['?'] * len(campos))})"
        self.conexion.execute(sql, valores)
        self.conexion.commit()  

    # Nuevo método para actualizar por ID
    def actualizar(self, objeto):
        campos = [attr for attr in vars(objeto) if attr != self.id_campo]
        valores = [getattr(objeto, campo) for campo in campos]
        sql = f"UPDATE {self.tabla} SET {', '.join([f'{campo} = ?' for campo in campos])} WHERE {self.id_campo} = ?"
        valores.append(getattr(objeto, self.id_campo))
        self.conexion.execute(sql, valores)
        self.conexion.commit()

    # Nuevo método para eliminar por ID
    def eliminar(self, id_valor):
        sql = f"DELETE FROM {self.tabla} WHERE {self.id_campo} = ?"
        self.conexion.execute(sql, (id_valor,))
        self.conexion.commit()

    # Nuevo método para obtener por ID
    def obtener_por_id(self, id_valor):
        sql = f"SELECT * FROM {self.tabla} WHERE {self.id_campo} = ?"
        fila = self.conexion.execute(sql, (id_valor,)).fetchone()
        return self.modelo_cls(**fila) if fila else None
    
    # Nuevo método para listar todos los registros
    def listar_todos(self):
        sql = f"SELECT * FROM {self.tabla}"
        filas = self.conexion.execute(sql).fetchall()
        return [self.modelo_cls(**fila) for fila in filas]
    
    # Nuevo método para verificar existencia
    def existe(self, id_valor):
        sql = f"SELECT 1 FROM {self.tabla} WHERE {self.id_campo} = ?"
        return self.conexion.execute(sql, (id_valor,)).fetchone() is not None

    # Nuevo método para contar registros
    def contar(self):
        sql = f"SELECT COUNT(*) FROM {self.tabla}"
        return self.conexion.execute(sql).fetchone()[0]
    
    # Nuevo método para filtrar por cualquier campo
    def filtrar_por(self, **kwargs):
        condiciones = [f"{k} = ?" for k in kwargs]
        valores = list(kwargs.values())
        sql = f"SELECT * FROM {self.tabla} WHERE {' AND '.join(condiciones)}"
        filas = self.conexion.execute(sql, valores).fetchall()
        return [self.modelo_cls(**fila) for fila in filas]

    # Método para exportar datos a una lista de diccionarios
    def exportar_a_dict(self):
        sql = f"SELECT * FROM {self.tabla}"
        filas = self.conexion.execute(sql).fetchall()
        return [dict(fila) for fila in filas]
    
    # Método para auditoría (ejemplo simple)
    def auditar_cambios(self, objeto, accion="modificación"):
        log = {
            "tabla": self.tabla,
            "id": getattr(objeto, self.id_campo),
            "accion": accion,
            "timestamp": datetime.now().isoformat()
        }
        print("AUDIT:", log)  # Podés reemplazar esto por escritura en archivo o tabla de auditoría