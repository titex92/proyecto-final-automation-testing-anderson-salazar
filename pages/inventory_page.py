from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


def _slug(product_name: str) -> str:
    """'Sauce Labs Backpack' -> 'sauce-labs-backpack' (usado en los ids de los botones)."""
    return product_name.lower().replace(" ", "-")


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    PRICES = (By.CLASS_NAME, "inventory_item_price")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def is_loaded(self) -> bool:
        return self.is_visible(self.TITLE) and self.text_of(self.TITLE) == "Products"

    def add_product(self, product_name: str):
        self.log.info("Agregando al carrito: %s", product_name)
        self.click((By.ID, f"add-to-cart-{_slug(product_name)}"))

    def cart_count(self) -> int:
        """Cantidad del badge del carrito (0 si no hay badge)."""
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def sort_by(self, value: str):
        """value: 'az', 'za', 'lohi' o 'hilo'."""
        self.log.info("Ordenando productos por '%s'", value)
        Select(self.find(self.SORT_SELECT)).select_by_value(value)

    def get_prices(self) -> list:
        return [float(p.text.replace("$", "")) for p in self.find_all(self.PRICES)]

    def get_product_names(self) -> list:
        return [n.text for n in self.find_all(self.NAMES)]

    def go_to_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.log.info("Cerrando sesión")
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
