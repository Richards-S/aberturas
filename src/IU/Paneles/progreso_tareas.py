# ui/progreso_tareas.py
from tkinter import Frame, Label, Scrollbar, VERTICAL, messagebox, Button
from tkinter.ttk import Treeview, Style, Progressbar
from dao.dao_map import DAO_MAP
from database.db_utils import obtener_tareas_sistema, actualizar_estado_tarea


def mostrar_panel_progreso(parent, abrir_modulo_callback=None):
    frame = Frame(parent, bg="#f4f4f4")
    frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

    Label(frame, text="📊 Panel de Progreso del Sistema", font=("Arial", 14, "bold"), bg="#f4f4f4").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

    style = Style()
    style.configure("Treeview", rowheight=28, font=("Arial", 10))
    style.configure("Treeview.Heading", font=("Arial", 10, "bold"))

    columnas = ("Módulo", "Tarea", "Estado")
    tabla = Treeview(frame, columns=columnas, show="headings", height=18)
    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, anchor="w", width=300 if col == "Tarea" else 150)

    scrollbar = Scrollbar(frame, orient=VERTICAL, command=tabla.yview)
    tabla.configure(yscrollcommand=scrollbar.set)

    tabla.grid(row=1, column=0, sticky="nsew")
    scrollbar.grid(row=1, column=1, sticky="ns")

    frame.grid_rowconfigure(1, weight=1)
    frame.grid_columnconfigure(0, weight=1)

    tareas = obtener_tareas_sistema()
    completadas = sum(1 for t in tareas if t["Estado"] == "✅")
    total = len(tareas)
    progreso = int((completadas / total) * 100)

    for tarea in tareas:
        item_id = tabla.insert("", "end", values=(tarea["Modulo"], tarea["Descripcion"], tarea["Estado"]))
        tag = "completado" if tarea["Estado"] == "✅" else "pendiente"
        tabla.item(item_id, tags=(tag,))

    # Doble clic para abrir módulo
    def abrir_tarea(event):
        seleccion = tabla.selection()
        if seleccion:
            valores = tabla.item(seleccion[0], "values")
            modulo, descripcion, estado = valores
            if abrir_modulo_callback:
                abrir_modulo_callback(modulo, descripcion)
            else:
                messagebox.showinfo("Abrir módulo", f"Abrir vista para:\n\n{modulo}\n{descripcion}")

    tabla.bind("<Double-1>", abrir_tarea)
    
    # Botón para marcar como completado
    def marcar_completado():
        seleccion = tabla.selection()
        if seleccion:
            valores = tabla.item(seleccion[0], "values")
            modulo, descripcion, _ = valores
            actualizar_estado_tarea(modulo, descripcion, "✅")
            tabla.item(seleccion[0], values=(modulo, descripcion, "✅"), tags=("completado",))
            tabla.tag_configure("completado", background="#d4f8d4")
            messagebox.showinfo("Tarea actualizada", f"✅ Tarea marcada como completada:\n\n{descripcion}")

    # Botón en la interfaz
    Button(frame, text="✅ Marcar como completada", command=marcar_completado).grid(
        row=2, column=0, columnspan=2, sticky="w", pady=(10, 0)
    )
    
    def recalcular_progreso():
        tareas_actualizadas = tabla.get_children()
        total = len(tareas_actualizadas)
        completadas = sum(1 for item in tareas_actualizadas if tabla.item(item)["values"][2] == "✅")
        nuevo_valor = int((completadas / total) * 100)
        barra["value"] = nuevo_valor
        progreso_label.config(text=f"Progreso: {nuevo_valor}%")

    def marcar_completado():
        seleccion = tabla.selection()
        if seleccion:
            modulo, descripcion, _ = tabla.item(seleccion[0], "values")
            actualizar_estado_tarea(modulo, descripcion, "✅")
            tabla.item(seleccion[0], values=(modulo, descripcion, "✅"), tags=("completado",))
            tabla.tag_configure("completado", background="#d4f8d4")
            recalcular_progreso()

    def marcar_pendiente():
        seleccion = tabla.selection()
        if seleccion:
            modulo, descripcion, _ = tabla.item(seleccion[0], "values")
            actualizar_estado_tarea(modulo, descripcion, "🔧")
            tabla.item(seleccion[0], values=(modulo, descripcion, "🔧"), tags=("pendiente",))
            tabla.tag_configure("pendiente", background="#fff3cd")
            recalcular_progreso()

    # Etiqueta y barra de progreso
    progreso_label = Label(frame, text=f"Progreso: {progreso}%", font=("Arial", 10), bg="#f4f4f4")
    progreso_label.grid(row=2, column=0, sticky="w", pady=(10, 0))
    barra = Progressbar(frame, length=400, value=progreso)
    barra.grid(row=3, column=0, columnspan=2, sticky="w", pady=(0, 10))

    # Botones de acción
    Button(frame, text="✅ Marcar como completada", command=marcar_completado).grid(row=4, column=0, sticky="w", pady=(5, 0))
    Button(frame, text="🔧 Marcar como pendiente", command=marcar_pendiente).grid(row=5, column=0, sticky="w", pady=(5, 10))

    return frame