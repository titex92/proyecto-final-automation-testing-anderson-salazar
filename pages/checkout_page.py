from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_information(self, first_name: str, last_name: str, postal_code: str):
        self.log.info("Completando datos de envío: %s %s (%s)", first_name, last_name, postal_code)
        self.write(self.FIRST_NAME, first_name)
        self.write(self.LAST_NAME, last_name)
        self.write(self.POSTAL_CODE, postal_code)

    def continue_to_overview(self):
        self.click(self.CONTINUE)

    def finish_purchase(self):
        self.click(self.FINISH)

    def get_confirmation_message(self) -> str:
        return self.text_of(self.COMPLETE_HEADER)

    def get_error_message(self) -> str:
        return self.text_of(self.ERROR)
