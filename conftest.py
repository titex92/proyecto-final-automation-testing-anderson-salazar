"""Fixtures globales y hooks de pytest.

- driver: abre/cierra Chrome por cada test (los tests son independientes).
- Hook de reporte: ante un fallo en un test de UI toma un screenshot, lo guarda en
  screenshots/ con nombre <test>_<fecha-hora>.png y lo incrusta en el reporte HTML.
- Fixture autouse: registra inicio y fin de cada test en el log.
"""
import base64
import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.logger import get_logger
from utils.screenshot import save_screenshot

log = get_logger("conftest")


@pytest.fixture
def driver():
    """WebDriver de Chrome. Usar HEADLESS=true para correr sin ventana (CI)."""
    options = Options()
    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # Evita el popup de contraseñas filtradas de Chrome que bloquea los clicks
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    log.info("Iniciando Chrome")
    web_driver = webdriver.Chrome(options=options)
    web_driver.implicitly_wait(0)  # solo esperas explícitas
    yield web_driver
    log.info("Cerrando Chrome")
    web_driver.quit()


@pytest.fixture(autouse=True)
def log_test_boundaries(request):
    log.info("=== INICIO: %s ===", request.node.name)
    yield
    log.info("=== FIN: %s ===", request.node.name)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.failed and report.when in ("setup", "call"):
        log.error("FALLÓ: %s | %s", item.name, call.excinfo.value if call.excinfo else "")
        web_driver = item.funcargs.get("driver")
        if web_driver is None:
            return  # test de API: no hay navegador que capturar
        try:
            path = save_screenshot(web_driver, item.name)
            log.error("Screenshot guardado en %s", path)
            from pytest_html import extras
            with open(path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode("utf-8")
            report.extras = getattr(report, "extras", []) + [extras.png(encoded, "Screenshot al fallar")]
        except Exception as error:  # nunca romper el reporte por un problema de captura
            log.error("No se pudo tomar el screenshot: %s", error)
