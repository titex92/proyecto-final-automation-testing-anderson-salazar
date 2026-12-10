"""Captura de pantallas con nombre descriptivo: <test>_<fecha-hora>.png"""
import re
from datetime import datetime
from pathlib import Path

SCREENSHOT_DIR = Path(__file__).resolve().parent.parent / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)


def save_screenshot(driver, test_name: str) -> Path:
    """Guarda un screenshot y devuelve su ruta."""
    safe_name = re.sub(r"[^\w\-]+", "_", test_name).strip("_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = SCREENSHOT_DIR / f"{safe_name}_{timestamp}.png"
    driver.save_screenshot(str(path))
    return path
