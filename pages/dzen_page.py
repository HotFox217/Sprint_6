from urllib.parse import urlsplit

import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class DzenPage(BasePage):
    URL = "https://dzen.ru/"

    def get_page_address(self):
        url = urlsplit(self.driver.current_url)
        return f"{url.scheme}://{url.netloc}{url.path}"

    @allure.step("Дождаться перенаправления на главную страницу Дзена")
    def is_open(self):
        try:
            return WebDriverWait(self.driver, 20).until(
                lambda driver: self.get_page_address() == self.URL
            )
        except TimeoutException:
            return False
