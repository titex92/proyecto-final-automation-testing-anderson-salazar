import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_csv, read_json

USER = read_json("login_data.json")["valid_users"][0]
PRODUCT = "Sauce Labs Backpack"
PRODUCT_2 = "Sauce Labs Bike Light"


@pytest.fixture
def inventory(driver):
    LoginPage(driver).load().login(USER["username"], USER["password"])
    page = InventoryPage(driver)
    assert page.is_loaded()
    return page


@pytest.mark.ui
@pytest.mark.smoke
def test_agregar_producto_al_carrito(driver, inventory):
    """TC-UI-06: agregar un producto actualiza el badge y aparece en el carrito."""
    inventory.add_product(PRODUCT)
    assert inventory.cart_count() == 1
    inventory.go_to_cart()
    assert PRODUCT in CartPage(driver).get_item_names()


@pytest.mark.ui
def test_quitar_producto_del_carrito(driver, inventory):
    """TC-UI-07: quitar un producto deja el carrito solo con el restante."""
    inventory.add_product(PRODUCT)
    inventory.add_product(PRODUCT_2)
    inventory.go_to_cart()
    cart = CartPage(driver)
    cart.remove_product(PRODUCT)
    assert cart.get_item_names() == [PRODUCT_2]


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.parametrize("buyer", read_csv("checkout_data.csv"), ids=lambda b: b["id"])
def test_checkout_completo(driver, inventory, buyer):
    """TC-UI-08: flujo completo login -> carrito -> checkout -> confirmación."""
    inventory.add_product(PRODUCT)
    inventory.go_to_cart()
    CartPage(driver).checkout()
    checkout = CheckoutPage(driver)
    checkout.fill_information(buyer["first_name"], buyer["last_name"], buyer["postal_code"])
    checkout.continue_to_overview()
    checkout.finish_purchase()
    assert "Thank you for your order" in checkout.get_confirmation_message()


@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.parametrize("buyer", read_csv("checkout_invalid.csv"), ids=lambda b: b["id"])
def test_checkout_con_datos_incompletos(driver, inventory, buyer):
    """TC-UI-09 (negativo): el checkout valida los campos obligatorios."""
    inventory.add_product(PRODUCT)
    inventory.go_to_cart()
    CartPage(driver).checkout()
    checkout = CheckoutPage(driver)
    checkout.fill_information(buyer["first_name"], buyer["last_name"], buyer["postal_code"])
    checkout.continue_to_overview()
    assert buyer["expected_error"] in checkout.get_error_message()
