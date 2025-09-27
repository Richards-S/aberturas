#🔄 Relación directa entre tablas sin pestañas

#🧩 Modularidad: podés cambiar entidades sin tocar el dashboard

#📊 Posibilidad de agregar métricas arriba o abajo

#🧼 Limpieza visual y sincronización inmediata

#plan para contruir el DashboardManager

""" DashboardManager (tk.Frame)
    ├── Menu lateral izquierdo (modular, con navegación e íconos)
    │   ├── Filtros por cliente, fecha, estado
    │   ├── Botones de acción (exportar, editar, auditoría)
    │   └── Navegación entre módulos
    │
    ├── Panel central de contenido (dinámico)
    │   ├── Tabla superior (ej: presupuestos por cliente)
    │   ├── Tabla inferior (ej: detalle/calculo del presupuesto)
    │   └── Panel de métricas (total, acumulado, promedio, última fecha)"""
    
    
"""✅ Paso a paso de integración
    🔹 Paso 1: Integrar MenuNavegacion con íconos
    
        📍 Ubicación: column=0, row=0, rowspan=3

        📦 Carga módulos como "cliente", "producto", "presupuesto"

        🔄 Llama a cargar_modulo() para renderizar el formulario correspondiente

    🔹 Paso 2: Integrar MenuLateral de acciones y filtros
    📍 Ubicación: debajo o dentro del mismo frame del menú de navegación

        🔍 Filtros aplican sobre la tabla superior

        📤 Exporta datos del módulo activo

        ✏️ Edita el registro seleccionado

        🪵 Muestra auditoría (puede abrir ventana emergente o panel lateral)

    🔹 Paso 3: Integrar TreeviewEntidad doble
    📍 Panel central (column=1)

        🧩 Tabla superior: muestra entidad principal (ej: presupuestos)

        🔄 Al seleccionar, actualiza tabla inferior (ej: detalle presupuesto)

        📦 Se conecta con GestorEntidad para cargar y editar

    🔹 Paso 4: Integrar Panel de métricas
    📍 Debajo de las tablas (row=2, column=1)

        📊 Muestra total de registros, acumulado, promedio, última fecha

        🔄 Se actualiza tras cada acción relevante

    🔹 Paso 5: Integrar FormularioDinamico (cuando se navega a un módulo)
    📍 Reemplaza el panel central con el formulario correspondiente

        🧠 Se genera con generador_formulario.py y GestorFactory

        🔄 Se conecta con validación, gestor, DAO y auditoría"""


import tkinter as tk
from componentes.treeview_entidad import TreeviewEntidad
from dao.dao_factory import get_dao


import tkinter as tk
from tkinter import ttk
from dao.dao_factory import get_dao
from generadores.generador_formularios import generar_formulario
from gestores.gestor_factory import get_gestor
from componentes.menu_lateral import MenuLateral
from componentes.treeview_entidad import TreeviewEntidad

class DashboardManager(tk.Frame):
    def __init__(self, root, conexion):
        super().__init__(root)
        self.root = root  # Ventana principal persistente
        self.conexion = conexion
        self.grid(row=0, column=0, sticky="nsew")
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        self.modulo_activo = None
        self.panel_contenido = None
        self.panel_tablas = None

        self.crear_menu_lateral()
        self.crear_panel_contenido()

    def crear_menu_lateral(self):
        dao_acciones = get_dao("Accion", self.conexion)
        acciones = [fila["nombre_accion"] for fila in dao_acciones.obtener_todos()]
        self.menu_lateral = MenuLateral(self, acciones=acciones, callback_accion=self.ejecutar_accion)
        self.menu_lateral.grid(row=0, column=0, rowspan=2, sticky="ns")

        #🔄 Menú lateral dinámico desde base de datos
        #🧩 Modularidad: cada acción se interpreta sin condicionales
        #📊 Submenús abren formularios según propósito
        #🧼 Flujo limpio y desacoplado

    def crear_panel_contenido(self):
        self.panel_contenido = ttk.Frame(self)
        self.panel_contenido.grid(row=0, column=1, sticky="nsew")
        self.panel_contenido.columnconfigure(0, weight=1)
        self.panel_contenido.rowconfigure(0, weight=1)

        #🔄 Contenedor dinámico para formularios y tablas
        #🧩 Reemplazo sin destruir el root
        #📊 Posibilidad de agregar métricas debajo
        #🧼 Limpieza visual y desacoplamiento

    def ejecutar_accion(self, accion):
        tipo, modo = self.mapear_accion(accion)
        self.modulo_activo = tipo
        self.cargar_formulario(tipo, modo)
        self.cargar_tablas(tipo)

        #🔄 Acción ejecutada sobre módulo activo
        #🧩 Modularidad: cada acción se interpreta por nombre
        #📊 Formulario y tabla se sincronizan
        #🧼 Flujo inmediato sin recarga global

    def mapear_accion(self, accion):
        partes = accion.split()
        tipo_entidad = partes[1]
        modo = partes[0].lower()
        return tipo_entidad, modo
    
    def cargar_formulario(self, tipo_entidad, modo="agregar"):
        for widget in self.panel_contenido.winfo_children():
            widget.destroy()

        def gestor_callback(formulario):
            return get_gestor(
                tipo_entidad=tipo_entidad,
                formulario=formulario,
                reglas={}, errores={}, campos_unicos=[], usuario="admin"
            )

        Formulario = generar_formulario(tipo_entidad, self.conexion, gestor_callback)
        form = Formulario(self.panel_contenido)
        form.grid(row=0, column=0, sticky="nsew")

        if modo == "editar":
            form.activar_modo_edicion()
        elif modo == "buscar":
            form.activar_modo_busqueda()

        #🔄 Formulario dinámico según entidad y modo
        #🧩 Modularidad: cada entidad define su lógica
        #📊 Posibilidad de validación y auditoría
        #🧼 Reemplazo limpio dentro del panel

    def cargar_tablas(self, tipo_entidad):
        columnas = get_dao.obtener_columnas(tipo_entidad)
        dao = get_dao.crear(tipo_entidad, self.conexion)
        datos = dao.obtener_todos()

        self.panel_tablas = ttk.Frame(self.panel_contenido)
        self.panel_tablas.grid(row=1, column=0, sticky="nsew")
        self.panel_tablas.columnconfigure(0, weight=1)
        self.panel_tablas.rowconfigure(0, weight=1)

        self.treeview = TreeviewEntidad(
            master=self.panel_tablas,
            columnas=columnas,
            on_seleccionar_callback=self.seleccionar_fila
        )
        self.treeview.grid(row=0, column=0, sticky="nsew")
        self.treeview.cargar_datos(datos)

        #🔄 Tabla dinámica editable con selección
        #🧩 Modularidad: columnas por entidad
        #📊 Posibilidad de métricas por selección
        #🧼 Independencia visual y funcional

    def seleccionar_fila(self, valores):
        print("Fila seleccionada:", valores)
        # Acá podés abrir edición, mostrar detalle, o actualizar métricas

        #🔄 Selección de campo editable
        #🧩 Modularidad: cada entidad define su respuesta
        #📊 Posibilidad de mostrar detalle o auditoría
        #🧼 Flujo limpio sin interferir con el dashboard

    