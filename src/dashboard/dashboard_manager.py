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

class DashboardManager(tk.Frame):
    
    #-----Menu y accion es de botones----
    def acciones_callback(self, modulo, accion):
        self.limpiar_panel_contenido()

        if accion in ["agregar", "editar", "eliminar", "buscar"]:
            self.cargar_formulario(modulo, modo=accion)

        elif accion == "listar":
            self.mostrar_tabla(modulo)

        elif modulo == "presupuesto" and accion == "ver detalle":
            self.mostrar_presupuesto_detallado()

        elif modulo == "presupuesto" and accion == "exportar":
            self.dao_presupuesto.exportar_a_csv("presupuestos.csv")
            
    #
    def limpiar_panel_contenido(self):
        for widget in self.panel_contenido.winfo_children():
            widget.destroy()

    #
    def mostrar_tabla(self, tipo_entidad):
        dao = get_dao(tipo_entidad)
        columnas = obtener_columnas_por_pragma(tipo_entidad, self.conexion)

        tree = TreeviewEntidad(
            master=self.panel_contenido,
            columnas=columnas,
            on_seleccionar_callback=lambda valores: print("Seleccionado:", valores)
        )
        tree.grid(row=0, column=0, sticky="nsew")
        registros = dao.listar_todos()
        tree.cargar_datos(registros)
        
    def cargar_formulario(self, tipo_entidad, modo="agregar"):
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

    