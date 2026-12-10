# Proyecto Final – Framework de Automatización de Pruebas

Framework de testing automatizado en **Python** que combina pruebas de **UI** (Selenium WebDriver + Page Object Model) y de **API** (Requests), con reportes HTML, capturas automáticas de pantalla ante fallos y logging.

**Autor:** Anderson Salazar

## 1. Propósito del proyecto
Demostrar un framework de automatización completo, mantenible y fácil de extender:
- **UI:** flujos reales sobre [saucedemo.com](https://www.saucedemo.com/) (login, ordenamiento, carrito, checkout, logout).
- **API:** pruebas sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/) (GET, POST, PUT, DELETE y un flujo encadenado).
- Tests **independientes** entre sí (cada test UI abre y cierra su propio navegador).

## 2. Tecnologías utilizadas
| Tecnología | Uso |
|---|---|
| Python 3.10+ | Lenguaje principal |
| Pytest | Framework de testing, parametrización y markers |
| Selenium WebDriver | Automatización de UI |
| Requests | Pruebas de API |
| pytest-html | Reporte HTML |
| logging | Registro de pasos clave |
| Git / GitHub / GitHub Actions | Versionado y CI |

## 3. Estructura del proyecto
```
├── .github/workflows/tests.yml   # CI: corre las pruebas en cada push
├── data/                         # Datos de prueba externos
│   ├── login_data.json
│   ├── checkout_data.csv
│   └── checkout_invalid.csv
├── pages/                        # Page Object Model (una clase por página)
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                       # test_login, test_inventory, test_cart_checkout
│   └── api/                      # test_posts_api
├── utils/                        # logger, data_reader, screenshot, api_client
├── reports/                      # report.html (generado)
├── screenshots/                  # capturas de tests fallidos (generado)
├── logs/                         # test_run.log (generado)
├── conftest.py                   # fixtures y hook de screenshots
├── pytest.ini                    # configuración de pytest y reporte
└── requirements.txt
```

**Agregar una prueba nueva:** crear la clase de la página en `pages/` (si hace falta) y un archivo `test_*.py` en `tests/ui` o `tests/api`. No hay que tocar nada más.

## 4. Instalación de dependencias
Requiere Python 3.10+ y Google Chrome instalado (Selenium Manager descarga el driver automáticamente).
```bash
git clone https://github.com/<usuario>/proyecto-final-automation-testing-anderson-salazar.git
cd proyecto-final-automation-testing-anderson-salazar
python -m venv venv
# Windows:  venv\Scripts\activate      |   Linux/Mac:  source venv/bin/activate
pip install -r requirements.txt
```

## 5. Ejecución de las pruebas
```bash
pytest                        # todas las pruebas (UI + API)
pytest tests/ui               # solo UI
pytest tests/api              # solo API
pytest -m smoke               # solo pruebas de humo
pytest -m negative            # solo escenarios negativos
HEADLESS=true pytest          # Chrome sin ventana (Windows PowerShell: $env:HEADLESS="true"; pytest)
```

## 6. Cómo interpretar los reportes
- **Reporte HTML – `reports/report.html`**: ábrelo en el navegador. Muestra el resumen (passed/failed), y por test: nombre, resultado, **duración** y el log capturado. En los tests **fallidos** se incluye el **screenshot** incrustado.
- **Screenshots – `screenshots/`**: se generan solo ante fallos con el formato `<nombre_test>_<AAAAMMDD_HHMMSS>.png`.
- **Log – `logs/test_run.log`**: registro cronológico (fecha, nivel, clase, mensaje) de cada paso: apertura de URLs, clicks, datos ingresados, requests HTTP con status y tiempo, inicio/fin y fallos de cada test.

## 7. Casos cubiertos
| ID | Tipo | Descripción |
|---|---|---|
| TC-UI-01 | UI | Login exitoso |
| TC-UI-02 | UI negativo | Login inválido (4 casos desde JSON) |
| TC-UI-03 | UI | Logout |
| TC-UI-04/05 | UI | Ordenamiento por precio y nombre |
| TC-UI-06/07 | UI | Agregar / quitar productos del carrito |
| TC-UI-08 | UI | Checkout completo (datos desde CSV) |
| TC-UI-09 | UI negativo | Checkout con campos obligatorios vacíos (CSV) |
| TC-API-01..03 | API GET | Post existente, inexistente (404), listado |
| TC-API-04 | API POST | Crear post (201) |
| TC-API-05 | API PUT | Actualizar post |
| TC-API-06 | API DELETE | Eliminar post |
| TC-API-07 | API encadenado | usuario → posts → comentarios |

## 8. Integración continua
`.github/workflows/tests.yml` ejecuta toda la suite en cada `push` (Chrome headless) y guarda `reports/`, `screenshots/` y `logs/` como **artefactos** de la ejecución (pestaña *Actions* del repositorio).

## 9. Flujo de trabajo con Git
Ramas por funcionalidad (`feature/ui-login`, `feature/api-posts`, `feature/reportes`, `feature/ci`) fusionadas a `main` mediante Pull Request, con commits descriptivos.
