# Configuración de entorno de desarrollo

La carpeta `config/` está destinada a archivos de configuración y variables de entorno.

- Usa el archivo `.env.example` como plantilla para crear tu propio `.env`.
- Puedes definir rutas de base de datos, modo debug, y otras variables necesarias para el entorno local.

Ejemplo de uso en Python:
```python
import os
from dotenv import load_dotenv
load_dotenv('config/.env')
DB_PATH = os.getenv('DB_PATH', 'proyecto_aberturas.db')
```

> Instala python-dotenv si quieres cargar variables automáticamente:
> `pip install python-dotenv`
