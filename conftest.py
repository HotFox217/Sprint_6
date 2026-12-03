import pytest
from selenium import webdriver

from pages.main_page import MainPage
from pages.order_page import OrderPage


@pytest.fixture
def driver():
    browser = webdriver.Firefox()
    try:
        browser.set_window_size(1440, 1000)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.open()
    page.accept_cookies()
    return page


@pytest.fixture
def order_page(main_page, driver):
    main_page.start_order("верхняя")
    page = OrderPage(driver)
    page.wait_for_customer_form()
    return page
