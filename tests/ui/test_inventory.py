import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_json

USER = read_json("login_data.json")["valid_users"][0]


@pytest.fixture
def inventory(driver):
    """Deja al test ya logueado en la página de productos."""
    LoginPage(driver).load().login(USER["username"], USER["password"])
    page = InventoryPage(driver)
    assert page.is_loaded()
    return page


@pytest.mark.ui
@pytest.mark.parametrize("order,reverse", [("lohi", False), ("hilo", True)], ids=["precio_asc", "precio_desc"])
def test_ordenar_por_precio(inventory, order, reverse):
    """TC-UI-04: el catálogo se ordena correctamente por precio."""
    inventory.sort_by(order)
    prices = inventory.get_prices()
    assert prices == sorted(prices, reverse=reverse)


@pytest.mark.ui
def test_ordenar_por_nombre_descendente(inventory):
    """TC-UI-05: el catálogo se ordena de Z a A."""
    inventory.sort_by("za")
    names = inventory.get_product_names()
    assert names == sorted(names, reverse=True)
