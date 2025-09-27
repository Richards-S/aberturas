from validaciones.validador_interactivo import ValidadorInteractivo  # Ajustá el import según tu estructura
from estilos.aplicar_todos import *
from tkinter import ttk
from tkinter import END



class FormBase(ttk.Frame):
    def __init__(self, master, campos, tipos_validacion=None, gestor=None):
        super().__init__(master)
        self.campos = {}
        self.gestor = gestor
        self.tipos_validacion = tipos_validacion or {}
        self.validador = ValidadorInteractivo(self)
        aplicar_todos_los_estilos()
        self._construir_formulario(campos)
        self._agregar_botones()

    def _construir_formulario(self, campos):
        for i, (nombre, etiqueta) in enumerate(campos.items()):
            ttk.Label(self, text=etiqueta).grid(row=i, column=0, padx=10, pady=5, sticky="e")
            entrada = ttk.Entry(self, name=f"entry_{nombre}")
            entrada.grid(row=i, column=1, padx=10, pady=5, sticky="we")
            self.campos[nombre] = entrada
            self.columnconfigure(1, weight=1)

            # Etiqueta de error
            label_error = ttk.Label(self, text="", foreground="red", name=f"label_error_{nombre}")
            label_error.grid(row=i, column=2, padx=5, sticky="w")
            setattr(self, f"label_error_{nombre}", label_error)

            # Validación en tiempo real
            tipo = self.tipos_validacion.get(nombre)
            if tipo:
                self.validador.validar_en_tiempo_real(entrada, tipo)

    def obtener_datos(self):
        return {nombre: widget.get() for nombre, widget in self.campos.items()}

    def _guardar(self):
        datos = self.obtener_datos()
        errores = self.validador.validar_formulario(datos)
        if not errores:
            if self.gestor:
                self.gestor.guardar(datos)
        else:
            print("Errores de validación:", errores)

    def _agregar_botones(self):
        fila = len(self.campos)
        contenedor = ttk.Frame(self)
        contenedor.grid(row=fila, column=0, columnspan=3, pady=10, sticky="e")

        ttk.Button(contenedor, text="Guardar", command=self._guardar).grid(row=0, column=0, padx=5)
        ttk.Button(contenedor, text="Cancelar", command=self._cancelar).grid(row=0, column=1, padx=5)

    def _cancelar(self):
        for nombre, widget in self.campos.items():
            widget.delete(0, END)
            self.validador.limpiar_error(widget)
            self.validador.limpiar_mensaje(nombre)



