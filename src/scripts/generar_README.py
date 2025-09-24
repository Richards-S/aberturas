import os
from datetime import datetime
from collections import defaultdict

# Carpetas útiles que queremos documentar
CARPETAS_UTILES = [
    "ui", "dao", "scripts", "database", "utils", "views",
    "IU", "controllers", "docs"
]

def contar_lineas(archivo):
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            return sum(1 for _ in f)
    except:
        return 0

def generar_mapa_directorio(ruta_base):
    mapa = []
    for carpeta, _, archivos in os.walk(ruta_base):
        nivel = carpeta.replace(ruta_base, "").count(os.sep)
        indent = "│   " * nivel
        carpeta_nombre = os.path.basename(carpeta)
        mapa.append(f"{indent}📂 {carpeta_nombre}")
        for archivo in archivos:
            if archivo.endswith(".py") and archivo != "__init__.py":
                ruta = os.path.join(carpeta, archivo)
                lineas = contar_lineas(ruta)
                mapa.append(f"{indent}│   └── {archivo}  ({lineas} líneas)")
    return "\n".join(mapa)

def detectar_modulos_sin_uso(ruta_base):
    todos = set()
    usados = set()

    for carpeta, _, archivos in os.walk(ruta_base):
        for archivo in archivos:
            if archivo.endswith(".py"):
                ruta = os.path.join(carpeta, archivo)
                nombre = archivo.replace(".py", "")
                todos.add(nombre)
                try:
                    with open(ruta, "r", encoding="utf-8") as f:
                        contenido = f.read()
                        for otro in todos:
                            if f"import {otro}" in contenido or f"from {otro}" in contenido:
                                usados.add(otro)
                except:
                    continue
    sin_uso = todos - usados
    return sorted(sin_uso)

def generar_readme():
    contenido = f"# 📦 Proyecto Aberturas — Documentación Técnica\n\n"
    contenido += f"Generado automáticamente el {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    contenido += "Este documento proporciona una visión general de la estructura del proyecto, incluyendo las principales carpetas y archivos, así como su propósito.\n\n"
    contenido += "## 🗂️ Estructura de carpetas\n"

    for carpeta in CARPETAS_UTILES:
        if os.path.exists(carpeta):
            estructura = generar_mapa_directorio(carpeta)
            contenido += f"\n### 📁 {carpeta.capitalize()}\n```\n{estructura}\n```\n"

    estructura_root = generar_mapa_directorio(".")
    contenido += f"\n### 📁 Raíz del proyecto\n```\n{estructura_root}\n```\n"

    modulos_sin_uso = detectar_modulos_sin_uso(".")
    contenido += "\n## 📊 Módulos sin uso detectados\n"
    contenido += f"{', '.join(modulos_sin_uso) if modulos_sin_uso else '✅ Todos los módulos están referenciados'}\n"

    contenido += """
## ✅ Tareas completadas
- Crear script `init_db.py`
- Crear DAO base
- Crear panel visual de progreso
- Precargar configuración por defecto
- Validaciones en formularios

## 🔧 Tareas pendientes
- Crear DAO para `Facturas` y `ConfiguracionSistema`
- Crear formularios visuales para `Facturas` y `ConfiguracionSistema`
- Registrar auditoría en cada acción
- Exportar facturas y ventas a CSV
- Agregar filtros visuales por módulo, estado y fecha

---

_Este archivo se actualiza automáticamente al ejecutar `scripts/generar_readme.py`_
"""

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(contenido)
    print("✅ README.md generado correctamente.")

if __name__ == "__main__":
    generar_readme()