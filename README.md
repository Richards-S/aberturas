# Sistema de Gestión de Aberturas

## Instalación del entorno

1. Instala Python 3.10+ desde https://www.python.org/
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecuta el sistema:
   ```bash
   python main.py
   ```

## Estructura del proyecto
- `models/` Modelos de datos y validaciones
- `controllers/` Lógica de negocio y acceso a datos
- `views/` Interfaz gráfica Tkinter
- `utils/` Utilidades (exportación, auditoría, helpers)
- `database/` Scripts de base de datos
- `scripts/` Herramientas de administración

## Scripts útiles
- `scripts/crear_admin.py`: Crea usuario admin
- `scripts/backup_db.py`: Backup de la base de datos
- `scripts/seed_data.py`: Carga datos de ejemplo
- `scripts/update_prices.py`: Actualiza precios masivamente

## Notas
- El sistema requiere permisos de escritura en la carpeta para guardar auditoría y sesiones.
- Para desarrollo, se recomienda usar un entorno virtual (venv).
