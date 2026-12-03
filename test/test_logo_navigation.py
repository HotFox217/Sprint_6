import allure

from constants import DZEN_URL
from pages.dzen_page import DzenPage


@allure.feature("Переходы по логотипам")
class TestLogoNavigation:
    @allure.title("Логотип «Самокат» возвращает с формы заказа на главную")
    def test_scooter_logo_returns_home(self, order_page, main_page):
        order_page.click_scooter_logo()
        assert main_page.is_open()

    @allure.title("Логотип Яндекса открывает главную страницу Дзена в новом окне")
    def test_yandex_logo_opens_dzen(self, order_page, driver):
        order_page.open_yandex_in_new_window()
        dzen_page = DzenPage(driver)
        assert dzen_page.is_open(), (
            f"Ожидали {DZEN_URL}, в новом окне открылась {dzen_page.get_page_address()}"
        )
