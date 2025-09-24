import tkinter as tk
from utils.table_scroll import TableWithScroll, crear_tabla_con_scroll, insertar_datos_en_tabla
from dao.dao_map import DAO_MAP
from dao.base_dao import BaseDAO
from tkinter import Frame, Label, Entry, Button

class BotonesMenu(tk.Frame, entidad=None):  
    
    def crear_layout(self):
        # Menú lateral
        self.menu_frame = tk.Frame(self, bg="#2e2e2e", width=200)
        self.menu_frame.grid(row=0, column=0, sticky="ns")
        self.menu_frame.grid_propagate(False)

        # Área de contenido
        self.content_frame = tk.Frame(self, bg="#1e1e1e")
        self.content_frame.grid(row=0, column=1, sticky="nsew")
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.generar_botones_menu()

    def generar_botones_menu(self):
        for i, (seccion, acciones) in enumerate(self.menu_items):
            seccion_label = tk.Label(
                self.menu_frame,
                text=seccion,
                bg="#2e2e2e",
                fg="#ffffff",
                font=("Segoe UI", 10, "bold"),
                anchor="w",
                padx=10
            )
            seccion_label.grid(row=i*10, column=0, sticky="ew", pady=(10, 0))

            for j, accion in enumerate(acciones):
                btn = tk.Button(
                    self.menu_frame,
                    text=accion,
                    bg="#3a3a3a",
                    fg="#ffffff",
                    activebackground="#505050",
                    activeforeground="#ffffff",
                    font=("Segoe UI", 9),
                    relief="flat",
                    command=lambda s=seccion, a=accion: self.ejecutar_accion(s, a)
                )
                btn.grid(row=i*10 + j + 1, column=0, sticky="ew", padx=10, pady=2)
                

    def consultar_base(entidad):
        dao = DAO_MAP.get(entidad)
        if dao:
            return dao.listar_todos()
        return []
    
    def consultar_base(entidad):
        dao = DAO_MAP.get(entidad)
        if dao and hasattr(dao, "listar_todos"):
            return dao.listar_todos()
        return []

    def listar_entidad(dashboard, entidad):
        datos = (entidad)
        if not datos:
            print(f"⚠️ No se encontraron datos para: {entidad}")
            return

        columnas = list({key for fila in datos for key in fila.keys()})

        # Destruir tabla anterior si existe
        if hasattr(dashboard, "tabla_dinamica"):
            dashboard.tabla_dinamica.destroy()
        if hasattr(dashboard, "frame_dinamica"):
            dashboard.frame_dinamica.destroy()

        # Crear nueva tabla con scroll
        dashboard.tabla_dinamica, dashboard.frame_dinamica = crear_tabla_con_scroll(
            parent=dashboard.content_frame,
            row=0,
            column=0,
            columnas=columnas
        )
        
    #🧩 2. crear_entidad(dashboard, entidad) python
    def crear_entidad(dashboard, entidad):
        print(f"Abrir formulario para crear nuevo {entidad}")
        # Aquí podrías cargar un formulario dinámico en content_frame
    #🧩 3. buscar_entidad(dashboard, entidad) python

    def buscar_entidad(dashboard, entidad):
        print(f"Abrir buscador para {entidad}")
        # Podés mostrar un campo de búsqueda y resultados en content_frame
    #🧩 4. actualizar_entidad(dashboard, entidad) python
    def actualizar_entidad(dashboard, entidad):
        print(f"Abrir vista para actualizar {entidad}")
        # Podés mostrar una tabla editable o un formulario con datos precargados
    #🧩 5. eliminar_entidad(dashboard, entidad) python
    def eliminar_entidad(dashboard, entidad):
        print(f"Abrir vista para eliminar {entidad}")
        # Podés mostrar una tabla con checkboxes o botones de eliminar
    #🧩 6. generar_reporte(dashboard) python
    def generar_reporte(dashboard):
        print("Generando reporte...")
        # Podés mostrar una tabla resumen, gráficos, exportar, etc.
    #🧩 7. ver_historial(dashboard) python
    def ver_historial(dashboard):
        print("Mostrando historial de reportes...")
        # Podés cargar una tabla con registros anteriores
