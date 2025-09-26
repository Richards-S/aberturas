# config/logging_config.py
import logging
import os

# Original logging configuration
def configurar_logging():
    logging.basicConfig(
        filename="logs/app.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

# Updated logging configuration to ensure the logs directory exists
def configurar_logging():
    ruta_logs = os.path.join(os.path.dirname(__file__), "..", "logs")
    os.makedirs(ruta_logs, exist_ok=True)
    
    # Set up logging configuration
    logging.basicConfig(
        filename=os.path.join(ruta_logs, "app.log"),
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )