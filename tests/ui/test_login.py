import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_json

DATA = read_json("login_data.json")


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.parametrize("user", DATA["valid_users"], ids=lambda u: u["id"])
def test_login_exitoso(driver, user):
    """TC-UI-01: un usuario válido accede al catálogo de productos."""
    LoginPage(driver).load().login(user["username"], user["password"])
    assert InventoryPage(driver).is_loaded(), "No se mostró la página de productos tras el login"
    assert "inventory" in driver.current_url


@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.parametrize("case", DATA["invalid_logins"], ids=lambda c: c["id"])
def test_login_invalido(driver, case):
    """TC-UI-02 (negativo): credenciales inválidas muestran el error esperado."""
    login = LoginPage(driver).load()
    login.login(case["username"], case["password"])
    assert case["expected_error"] in login.get_error_message()
    assert "inventory" not in driver.current_url


@pytest.mark.ui
def test_logout(driver):
    """TC-UI-03: el usuario cierra sesión y vuelve al login."""
    user = DATA["valid_users"][0]
    LoginPage(driver).load().login(user["username"], user["password"])
    inventory = InventoryPage(driver)
    assert inventory.is_loaded()
    inventory.logout()
    assert LoginPage(driver).is_visible(LoginPage.LOGIN_BUTTON)
