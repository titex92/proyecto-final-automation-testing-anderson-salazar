from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.inventory_page import _slug


class CartPage(BasePage):
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_item_names(self) -> list:
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def remove_product(self, product_name: str):
        self.log.info("Quitando del carrito: %s", product_name)
        self.click((By.ID, f"remove-{_slug(product_name)}"))

    def items_count(self) -> int:
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
