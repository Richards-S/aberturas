
#✅ Inserción con validación de duplicados

#🧾 Vista previa antes de guardar

#🔄 Opción de guardar duplicados con confirmación

#🪵 Auditoría con usuario y timestamp

#📋 CRUD completo: insertar, actualizar, eliminar, obtener, listar, contar, filtrar

#📤 Exportación a CSV y dict

import sqlite3
import csv
from datetime import datetime
from tkinter import messagebox

class BaseDAO:
    def __init__(self, modelo_cls, tabla, id_campo):
        self.modelo_cls = modelo_cls
        self.tabla = tabla
        self.id_campo = id_campo
        self.conexion = sqlite3.connect("base.db")
        self.conexion.row_factory = sqlite3.Row

    # ✅ Inserción con validación de duplicados y confirmación
    def insertar(self, objeto, campos_unicos=None, usuario="sistema", permitir_duplicado=False):
        if campos_unicos:
            claves = {campo: getattr(objeto, campo) for campo in campos_unicos}
            if self.es_duplicado(**claves):
                if not permitir_duplicado:
                    resumen = self.obtener_resumen(objeto)
                    confirmar = messagebox.askyesno(
                        "Registro duplicado",
                        f"Ya existe un registro con estos datos clave:\n\n{resumen}\n\n¿Deseás guardar de todas maneras?"
                    )
                    if not confirmar:
                        self.auditar_cambios(objeto, accion="cancelado_por_duplicado", usuario=usuario)
                        return
                    else:
                        self.auditar_cambios(objeto, accion="inserción_duplicada_confirmada", usuario=usuario)

        campos = [attr for attr in vars(objeto) if attr != self.id_campo]
        valores = [getattr(objeto, campo) for campo in campos]
        sql = f"INSERT INTO {self.tabla} ({', '.join(campos)}) VALUES ({', '.join(['?'] * len(campos))})"
        self.conexion.execute(sql, valores)
        self.conexion.commit()
        self.auditar_cambios(objeto, accion="inserción", usuario=usuario)

    # 🔄 Actualizar por ID
    def actualizar(self, objeto, usuario="sistema"):
        campos = [attr for attr in vars(objeto) if attr != self.id_campo]
        valores = [getattr(objeto, campo) for campo in campos]
        sql = f"UPDATE {self.tabla} SET {', '.join([f'{campo} = ?' for campo in campos])} WHERE {self.id_campo} = ?"
        valores.append(getattr(objeto, self.id_campo))
        self.conexion.execute(sql, valores)
        self.conexion.commit()
        self.auditar_cambios(objeto, accion="actualización", usuario=usuario)

    # ❌ Eliminar por ID
    def eliminar(self, id_valor, usuario="sistema"):
        sql = f"DELETE FROM {self.tabla} WHERE {self.id_campo} = ?"
        self.conexion.execute(sql, (id_valor,))
        self.conexion.commit()
        self.auditar_cambios_simple(id_valor, accion="eliminación", usuario=usuario)

    # 🔍 Obtener por ID
    def obtener_por_id(self, id_valor):
        sql = f"SELECT * FROM {self.tabla} WHERE {self.id_campo} = ?"
        fila = self.conexion.execute(sql, (id_valor,)).fetchone()
        return self.modelo_cls(**fila) if fila else None

    # 📋 Listar todos
    def listar_todos(self):
        sql = f"SELECT * FROM {self.tabla}"
        filas = self.conexion.execute(sql).fetchall()
        return [self.modelo_cls(**fila) for fila in filas]

    # 🔢 Contar registros
    def contar(self):
        sql = f"SELECT COUNT(*) FROM {self.tabla}"
        return self.conexion.execute(sql).fetchone()[0]

    # 🔎 Filtrar por campos
    def filtrar_por(self, **kwargs):
        condiciones = [f"{k} = ?" for k in kwargs]
        valores = list(kwargs.values())
        sql = f"SELECT * FROM {self.tabla} WHERE {' AND '.join(condiciones)}"
        filas = self.conexion.execute(sql, valores).fetchall()
        return [self.modelo_cls(**fila) for fila in filas]

    # ✅ Verificar duplicado
    def es_duplicado(self, **campos_clave):
        condiciones = [f"{k} = ?" for k in campos_clave]
        valores = list(campos_clave.values())
        sql = f"SELECT 1 FROM {self.tabla} WHERE {' AND '.join(condiciones)}"
        return self.conexion.execute(sql, valores).fetchone() is not None

    # 📄 Vista previa
    def obtener_resumen(self, objeto):
        return "\n".join([f"{campo}: {getattr(objeto, campo)}" for campo in vars(objeto)])

    # 📤 Exportar a dict
    def exportar_a_dict(self):
        sql = f"SELECT * FROM {self.tabla}"
        filas = self.conexion.execute(sql).fetchall()
        return [dict(fila) for fila in filas]

    # 📤 Exportar a CSV
    def exportar_a_csv(self, ruta_archivo):
        datos = self.exportar_a_dict()
        if not datos:
            return
        with open(ruta_archivo, mode="w", newline="", encoding="utf-8") as archivo:
            writer = csv.DictWriter(archivo, fieldnames=datos[0].keys())
            writer.writeheader()
            writer.writerows(datos)

    # 🪵 Auditoría completa
    def auditar_cambios(self, objeto, accion="modificación", usuario="sistema"):
        log = {
            "tabla": self.tabla,
            "id": getattr(objeto, self.id_campo),
            "accion": accion,
            "usuario": usuario,
            "timestamp": datetime.now().isoformat()
        }
        print("AUDIT:", log)

    # 🪵 Auditoría simple (sin objeto)
    def auditar_cambios_simple(self, id_valor, accion="modificación", usuario="sistema"):
        log = {
            "tabla": self.tabla,
            "id": id_valor,
            "accion": accion,
            "usuario": usuario,
            "timestamp": datetime.now().isoformat()
        }
        print("AUDIT:", log)
