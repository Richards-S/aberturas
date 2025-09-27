import tkinter as tk
from tkinter import ttk, filedialog
import csv
from collections import Counter

class TableWithScroll(tk.Frame):
    def __init__(self, parent, columnas, on_double_click=None):
        super().__init__(parent)
        self.columnas = columnas
        self.on_double_click = on_double_click
        self.datos_originales = []

        # Scrollbars
        self.scroll_y = tk.Scrollbar(self, orient="vertical")
        self.scroll_x = tk.Scrollbar(self, orient="horizontal")

        # Treeview
        self.tree = ttk.Treeview(
            self,
            columns=columnas,
            show="headings",
            yscrollcommand=self.scroll_y.set,
            xscrollcommand=self.scroll_x.set,
            selectmode="browse"
        )

        for col in columnas:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=150)

        # Layout
        self.tree.grid(row=0, column=0, sticky="nsew")
        self.scroll_y.grid(row=0, column=1, sticky="ns")
        self.scroll_x.grid(row=1, column=0, sticky="ew")

        self.scroll_y.config(command=self.tree.yview)
        self.scroll_x.config(command=self.tree.xview)

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Eventos
        if self.on_double_click:
            self.tree.bind("<Double-1>", self._doble_click)

    def insertar_datos(self, datos):
        self.limpiar()
        self.datos_originales = datos
        for fila in datos:
            valores = [fila.get(col, "") for col in self.columnas]
            estado = str(fila.get("Estado", "")).strip().lower()
            tag = estado if estado in ["pendiente", "pagado", "vendido", "encurso", "cancelado"] else ""
            self.tree.insert("", "end", values=valores, tags=(tag,))
        self._aplicar_colores_por_estado()

    def limpiar(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

    def exportar_csv(self):
        archivo = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if not archivo:
            return
        with open(archivo, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(self.columnas)
            for item in self.tree.get_children():
                writer.writerow(self.tree.item(item)["values"])

    def filtrar_por_columna(self, columna, valor):
        filtrados = [fila for fila in self.datos_originales if str(fila.get(columna, "")).lower() == str(valor).lower()]
        self.insertar_datos(filtrados)

    def mostrar_resumen_por_estado(self):
        estados = [str(fila.get("Estado", "")).strip().lower() for fila in self.datos_originales]
        resumen = Counter(estados)
        print("📊 Resumen por estado:")
        for estado, cantidad in resumen.items():
            print(f"  - {estado.capitalize()}: {cantidad}")

    def _aplicar_colores_por_estado(self):
        self.tree.tag_configure("pendiente", background="#FFF3CD")
        self.tree.tag_configure("pagado", background="#D4EDDA")
        self.tree.tag_configure("vendido", background="#CCE5FF")
        self.tree.tag_configure("encurso", background="#E2E3E5")
        self.tree.tag_configure("cancelado", background="#F8D7DA")

    def _doble_click(self, event):
        item_id = self.tree.focus()
        if item_id:
            valores = self.tree.item(item_id)["values"]
            if self.on_double_click:
                self.on_double_click(valores)