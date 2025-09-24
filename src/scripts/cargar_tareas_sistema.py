from database.db_utils import get_connection

TAREAS_PREDEFINIDAS = [
    ("Base de datos", "Crear script crear_tablas()", "🔧"),
    ("Base de datos", "Definir relaciones entre entidades", "🔧"),
    ("Organización", "Centralizar inicialización en init_db.py", "🔧"),
    ("DAO", "Crear BaseDAO con métodos CRUD", "🔧"),
    ("UI", "Organizar carpeta /ui/", "🔧"),
    ("Validaciones", "Detectar fecha actual como campo no editable", "🔧"),
    ("Validaciones", "Mostrar alertas visuales en labels si se modifican precios", "🔧"),
    ("UI", "Crear formulario visual para ConfiguracionNegocio", "🔧"),
    ("Extras", "Registrar auditoría al modificar configuración", "🔧"),
    ("Extras", "Exportar reportes de ventas a CSV", "🔧"),
]

def cargar_tareas():
    conn = get_connection()
    for modulo, descripcion, estado in TAREAS_PREDEFINIDAS:
        conn.execute("""
            INSERT INTO TareasSistema (Modulo, Descripcion, Estado)
            SELECT ?, ?, ?
            WHERE NOT EXISTS (
                SELECT 1 FROM TareasSistema WHERE Modulo = ? AND Descripcion = ?
            )
        """, (modulo, descripcion, estado, modulo, descripcion))
    conn.commit()
    conn.close()
    print("✅ Tareas precargadas correctamente.")
    
TAREAS = [
    # Completadas
    ("Base de datos", "Crear script crear_tablas()", "✅"),
    ("Base de datos", "Definir relaciones entre entidades", "✅"),
    ("Organización", "Centralizar inicialización en init_db.py", "✅"),
    ("UI", "Crear panel visual de progreso", "✅"),
    ("Validaciones", "Evitar duplicado en ConfiguracionNegocio", "✅"),
    ("Extras", "Precargar configuración por defecto", "✅"),

    # Pendientes
    ("DAO", "Crear DAO para ConfiguracionSistema", "🔧"),
    ("DAO", "Crear DAO para Facturas", "🔧"),
    ("DAO", "Crear DAO para Ventas", "🔧"),
    ("UI", "Crear vista para editar ConfiguracionSistema", "🔧"),
    ("UI", "Crear formulario para Facturas", "🔧"),
    ("UI", "Crear formulario para Ventas", "🔧"),
    ("Validaciones", "Evitar ventas sin presupuesto válido", "🔧"),
    ("Validaciones", "Evitar facturas sin venta asociada", "🔧"),
    ("Extras", "Agregar auditoría al modificar ConfiguracionSistema", "🔧"),
    ("Extras", "Agregar exportación de facturas a CSV", "🔧"),
]

def cargar_tareas():
    conn = get_connection()
    for modulo, descripcion, estado in TAREAS:
        conn.execute("""
            INSERT INTO TareasSistema (Modulo, Descripcion, Estado)
            SELECT ?, ?, ?
            WHERE NOT EXISTS (
                SELECT 1 FROM TareasSistema WHERE Modulo = ? AND Descripcion = ?
            )
        """, (modulo, descripcion, estado, modulo, descripcion))
    conn.commit()
    conn.close()
    print("✅ Tareas cargadas correctamente.")

if __name__ == "__main__":
    cargar_tareas()