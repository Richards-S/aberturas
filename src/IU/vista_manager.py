class VistaManager:
    def __init__(self, contenedor, aplicar_tema=None):
        self.contenedor = contenedor
        self.vista_actual = None
        self.aplicar_tema = aplicar_tema

    def mostrar(self, vista_cls, *args, **kwargs):
        self.limpiar()
        self._crear_vista(vista_cls, *args, **kwargs)

    def _crear_vista(self, vista_cls, *args, **kwargs):
        self.vista_actual = vista_cls(self.contenedor, *args, **kwargs)

        if self.aplicar_tema:
            self.aplicar_tema(self.vista_actual)

        self.vista_actual.grid(row=0, column=0, sticky="nsew")
        
    def limpiar(self):
        for widget in self.contenedor.winfo_children():
            widget.destroy()

    
    


