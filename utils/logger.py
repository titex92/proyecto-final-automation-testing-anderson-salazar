"""Configuración centralizada de logging.

Cada logger escribe en logs/test_run.log. La salida por consola y la sección
"Captured log" del reporte HTML las maneja pytest (ver pytest.ini).
"""
import logging
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "test_run.log"

_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"


def get_logger(name: str) -> logging.Logger:
    """Devuelve un logger con handler a archivo (se crea una sola vez por nombre)."""
    logger = logging.getLogger(name)
    if not any(isinstance(h, logging.FileHandler) for h in logger.handlers):
        logger.setLevel(logging.DEBUG)
        handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
        handler.setFormatter(logging.Formatter(_FORMAT))
        logger.addHandler(handler)
    return logger
