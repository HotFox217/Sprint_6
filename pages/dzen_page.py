import allure
from selenium.common.exceptions import TimeoutException

from constants import DZEN_URL
from pages.base_page import BasePage


class DzenPage(BasePage):
    @allure.step("Дождаться перенаправления на главную страницу Дзена")
    def is_open(self):
        try:
            self.wait_for_page_address(DZEN_URL, timeout=20)
        except TimeoutException:
            return False
        return True
