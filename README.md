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