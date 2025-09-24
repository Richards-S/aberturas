from tkinter import Frame, Label, Scrollbar, VERTICAL, Button, messagebox
from tkinter.ttk import Treeview, Style, Progressbar
from database.db_utils import obtener_tareas_sistema, actualizar_estado_tarea
from tkinter.ttk import Combobox
from database.db_utils import exportar_tabla_a_csv

class PanelProgreso(Frame):
    def __init__(self, parent, abrir_modulo_callback=None):
        super().__init__(parent, bg="#f4f4f4")
        self.abrir_modulo_callback = abrir_modulo_callback
        self._crear_interfaz()

    def _crear_interfaz(self):
        Label(self, text="📊 Panel de Progreso del Sistema", font=("Arial", 14, "bold"), bg="#f4f4f4").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        style = Style()
        style.configure("Treeview", rowheight=28, font=("Arial", 10))
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"))

        self.columnas = ("Módulo", "Tarea", "Estado")
        self.tabla = Treeview(self, columns=self.columnas, show="headings", height=18)
        for col in self.columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor="w", width=300 if col == "Tarea" else 150)

        scrollbar = Scrollbar(self, orient=VERTICAL, command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)

        self.tabla.grid(row=1, column=0, sticky="nsew")
        scrollbar.grid(row=1, column=1, sticky="ns")

        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.tabla.bind("<Double-1>", self._abrir_tarea)

        self.progreso_label = Label(self, text="", font=("Arial", 10), bg="#f4f4f4")
        self.progreso_label.grid(row=2, column=0, sticky="w", pady=(10, 0))
        self.barra = Progressbar(self, length=400)
        self.barra.grid(row=3, column=0, columnspan=2, sticky="w", pady=(0, 10))

        Button(self, text="✅ Marcar como completada", command=self._marcar_completado).grid(row=4, column=0, sticky="w", pady=(5, 0))
        Button(self, text="🔧 Marcar como pendiente", command=self._marcar_pendiente).grid(row=5, column=0, sticky="w", pady=(5, 10))

        self._cargar_tareas()

    def _cargar_tareas(self):
        self.tabla.delete(*self.tabla.get_children())
        modulo_seleccionado = self.filtro_modulo.get()
        tareas = obtener_tareas_sistema()
        if modulo_seleccionado != "Todos":
            tareas = [t for t in tareas if t["Modulo"] == modulo_seleccionado]

        for tarea in tareas:
            item_id = self.tabla.insert("", "end", values=(tarea["Modulo"], tarea["Descripcion"], tarea["Estado"]))
            tag = "completado" if tarea["Estado"] == "✅" else "pendiente"
            self.tabla.item(item_id, tags=(tag,))
            if tarea["Estado"] == "✅":
                self.completadas += 1

        self.tabla.tag_configure("completado", background="#d4f8d4")
        self.tabla.tag_configure("pendiente", background="#fff3cd")
        self._actualizar_barra()

    def _actualizar_barra(self):
        progreso = int((self.completadas / self.total) * 100) if self.total else 0
        self.barra["value"] = progreso
        self.progreso_label.config(text=f"Progreso: {progreso}%")

    def _abrir_tarea(self, event):
        seleccion = self.tabla.selection()
        if seleccion:
            modulo, descripcion, _ = self.tabla.item(seleccion[0], "values")
            if self.abrir_modulo_callback:
                self.abrir_modulo_callback(modulo, descripcion)
            else:
                messagebox.showinfo("Abrir módulo", f"Abrir vista para:\n\n{modulo}\n{descripcion}")

    def _marcar_completado(self):
        seleccion = self.tabla.selection()
        if seleccion:
            modulo, descripcion, _ = self.tabla.item(seleccion[0], "values")
            actualizar_estado_tarea(modulo, descripcion, "✅")
            self._cargar_tareas()

    def _marcar_pendiente(self):
        seleccion = self.tabla.selection()
        if seleccion:
            modulo, descripcion, _ = self.tabla.item(seleccion[0], "values")
            actualizar_estado_tarea(modulo, descripcion, "🔧")
            self._cargar_tareas()
            
    def _crear_interfaz(self):
    # ... antes de cargar la tabla
        self.modulos = sorted(set(t["Modulo"] for t in obtener_tareas_sistema()))
        self.filtro_modulo = Combobox(self, values=["Todos"] + self.modulos, state="readonly")
        self.filtro_modulo.set("Todos")
        self.filtro_modulo.grid(row=0, column=1, sticky="e", padx=(0, 10))
        self.filtro_modulo.bind("<<ComboboxSelected>>", lambda e: self._cargar_tareas())
        
    