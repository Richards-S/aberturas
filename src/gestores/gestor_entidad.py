#✅ Validación visual y lógica

#🔄 CRUD completo

#🧾 Confirmación previa con vista resumen

#🔁 Inserción con duplicados permitidos bajo confirmación

#🪵 Auditoría con usuario y timestamp

#📤 Exportación a CSV y dict

import tkinter as tk
from tkinter import messagebox


class GestorEntidad:
    def __init__(self, formulario, dao, validador, campos_unicos=None, usuario="sistema"):
        self.formulario = formulario
        self.dao = dao
        self.validador = validador
        self.campos_unicos = campos_unicos or []
        self.usuario = usuario

    def guardar(self, campos):
        errores = self.validador.validar_formulario(campos)
        if errores:
            messagebox.showerror("Error", "Hay campos inválidos. Verificá los resaltados en rojo.")
            return

        entidad = self.dao.modelo_cls(**campos)
        self.dao.insertar(entidad, campos_unicos=self.campos_unicos, usuario=self.usuario)

        messagebox.showinfo("Éxito", "Registro guardado correctamente")
        self.formulario.limpiar_formulario()
        self.formulario.actualizar_tabla()

    def actualizar(self, id_registro, campos):
        errores = self.validador.validar_formulario(campos)
        if errores:
            messagebox.showerror("Error", "Hay campos inválidos. Verificá los resaltados en rojo.")
            return

        entidad = self.dao.modelo_cls(**campos)
        setattr(entidad, self.dao.id_campo, id_registro)
        self.dao.actualizar(entidad, usuario=self.usuario)

        messagebox.showinfo("Éxito", "Registro actualizado correctamente")
        self.formulario.limpiar_formulario()
        self.formulario.actualizar_tabla()

    def eliminar(self, id_registro):
        confirmar = messagebox.askyesno("Confirmar", "¿Seguro que querés eliminar este registro?")
        if confirmar:
            self.dao.eliminar(id_registro, usuario=self.usuario)
            messagebox.showinfo("Eliminado", "Registro eliminado correctamente")
            self.formulario.actualizar_tabla()

    def obtener_por_id(self, id_registro):
        return self.dao.obtener_por_id(id_registro)

    def cargar_en_formulario(self, entidad):
        for campo in vars(entidad):
            entry = getattr(self.formulario, f"entry_{campo}", None)
            if entry:
                entry.delete(0, tk.END)
                entry.insert(0, str(getattr(entidad, campo)))
