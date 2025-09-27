import tkinter as tk
from tkinter import ttk, colorchooser, messagebox
from estilos.aplicar_todos import aplicar_todos_los_estilos
from config.tema_config import (
    config_actual,
    aplicar_tema_personalizado,
    guardar_tema_en_ini,
    cargar_tema_desde_ini
)
from estilos.aplicar_todos import aplicar_todos_los_estilos

def aplicar_config_personalizada(root=None):
    estilo = ttk.Style()
    estilo.theme_use("clam")
    estilo.configure(".", background=config_actual["fondo"], foreground=config_actual["texto"], font=("Segoe UI", 10))
    estilo.configure("TEntry", fieldbackground=config_actual["entrada"], foreground=config_actual["texto"])
    estilo.configure("TButton", background=config_actual["boton"], foreground=config_actual["texto"])
    aplicar_todos_los_estilos(config_actual)
    if root:
        root.configure(bg=config_actual["fondo"])

def mostrar_preview():
    root = tk.Tk()
    root.title("Vista previa de tema personalizado")
    root.geometry("600x600")
    root.columnconfigure(0, weight=1)

    combo = ttk.Combobox(root, values=["oscuro", "claro", "profesional"], state="readonly")
    combo.grid(row=0, column=0, padx=10, pady=10)

    tema_inicial = cargar_tema_desde_ini()

    # Validación extra para evitar errores
    if not isinstance(tema_inicial, str) or not tema_inicial.strip():
        tema_inicial = "oscuro"

    valores = list(combo["values"])
    if tema_inicial not in valores:
        valores.append(tema_inicial)

    combo["values"] = valores
    combo.set(tema_inicial)

    aplicar_tema_personalizado(tema_inicial)
    aplicar_config_personalizada(root)

    ttk.Label(root, text="Etiqueta de ejemplo", style="Etiqueta.TLabel").grid(row=0, column=0, padx=20, pady=10, sticky="ew")
    ttk.Entry(root).grid(row=1, column=0, padx=20, pady=10, sticky="ew")
    ttk.Checkbutton(root, text="Opción").grid(row=2, column=0, padx=20, pady=10, sticky="w")
    ttk.Button(root, text="Botón de ejemplo", style="BotonAzul.TButton").grid(row=3, column=0, padx=20, pady=10)

    ttk.Label(root, text="Seleccionar tema:").grid(row=4, column=0, padx=20, pady=(20, 5), sticky="w")
    combo = ttk.Combobox(root, values=["oscuro", "claro", "profesional"], state="readonly")
    combo.set(tema_inicial)
    combo.grid(row=5, column=0, padx=20, pady=5, sticky="ew")

    def cambiar_tema(event=None):
        nuevo_tema = combo.get()
        aplicar_tema_personalizado(nuevo_tema)
        guardar_tema_en_ini()
        aplicar_config_personalizada(root)

    combo.bind("<<ComboboxSelected>>", cambiar_tema)

    ttk.Label(root, text="🎨 Personalizar colores:").grid(row=6, column=0, padx=20, pady=(20, 5), sticky="w")
    fila = 7
    for clave in config_actual:
        ttk.Button(root, text=f"Color de {clave}", command=lambda c=clave: seleccionar_color(c, root)).grid(row=fila, column=0, padx=20, pady=5, sticky="ew")
        fila += 1

    ttk.Button(root, text="💾 Exportar configuración", command=exportar_config).grid(row=fila, column=0, padx=20, pady=20, sticky="ew")

    root.mainloop()

def seleccionar_color(clave, root):
    color = colorchooser.askcolor(title=f"Seleccionar color para {clave}")[1]
    if color:
        config_actual[clave] = color
        aplicar_config_personalizada(root)

def exportar_config():
    try:
        with open("tema_personalizado.ini", "w") as f:
            for clave, valor in config_actual.items():
                f.write(f"{clave}={valor}\n")
        messagebox.showinfo("Exportación exitosa", "🎨 Tema guardado en tema_personalizado.ini")
    except Exception as e:
        messagebox.showerror("Error al exportar", f"No se pudo guardar el archivo:\n{e}")

if __name__ == "__main__":
    mostrar_preview()

