from urllib.parse import urlsplit

import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators.base_page_locators import BasePageLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_url(self, url):
        self.driver.get(url)

    def wait_for_url(self, url):
        self.wait.until(EC.url_to_be(url))

    def get_page_address(self):
        url = urlsplit(self.driver.current_url)
        return f"{url.scheme}://{url.netloc}{url.path}"

    def wait_for_page_address(self, url, timeout):
        WebDriverWait(self.driver, timeout).until(
            lambda _: self.get_page_address() == url
        )

    def wait_until_hidden(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    def visible_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        def click_when_ready(driver):
            element = EC.element_to_be_clickable(locator)(driver)
            if not element:
                return False
            element.click()
            return True

        # Во время прокрутки изображение самоката может на мгновение перекрыть кнопку.
        WebDriverWait(self.driver, 10, ignored_exceptions=(ElementClickInterceptedException,)).until(
            click_when_ready
        )

    def enter_text(self, locator, text):
        field = self.visible_element(locator)
        field.clear()
        field.send_keys(text)

    def scroll_to(self, locator):
        element = self.visible_element(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'})", element
        )

    @allure.step("Закрыть уведомление о cookie")
    def accept_cookies(self):
        self.click(BasePageLocators.COOKIE_BUTTON)

    @allure.step("Нажать логотип «Самокат»")
    def click_scooter_logo(self):
        self.click(BasePageLocators.SCOOTER_LOGO)

    @allure.step("Нажать логотип Яндекса и перейти в новое окно")
    def open_yandex_in_new_window(self):
        previous_windows = set(self.driver.window_handles)
        self.click(BasePageLocators.YANDEX_LOGO)
        self.wait.until(EC.new_window_is_opened(previous_windows))
        new_window, = set(self.driver.window_handles) - previous_windows
        self.driver.switch_to.window(new_window)
