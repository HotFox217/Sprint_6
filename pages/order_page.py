import allure
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from locators.order_page_locators import OrderPageLocators as Locators
from pages.base_page import BasePage


class OrderPage(BasePage):
    @allure.step("Проверить, что открылась форма получателя")
    def is_open(self):
        return self.visible_element(Locators.FIRST_NAME).is_displayed()

    @allure.step("Заполнить данные получателя и перейти к аренде")
    def fill_customer(self, first_name, last_name, address, metro, phone):
        self.enter_text(Locators.FIRST_NAME, first_name)
        self.enter_text(Locators.LAST_NAME, last_name)
        self.enter_text(Locators.ADDRESS, address)
        self.enter_text(Locators.METRO, metro)
        self.click(Locators.station(metro))
        self.enter_text(Locators.PHONE, phone)
        self.click(Locators.NEXT_BUTTON)

    @allure.step("Выбрать дату, срок и цвет, ввести комментарий")
    def fill_rental(self, delivery_date, period, color, comment):
        self.enter_text(Locators.DELIVERY_DATE, delivery_date)
        self.visible_element(Locators.DELIVERY_DATE).send_keys(Keys.ENTER)
        self.click(Locators.RENTAL_PERIOD)
        self.click(Locators.rental_option(period))
        self.click(Locators.scooter_color(color))
        self.enter_text(Locators.COMMENT, comment)

    @allure.step("Нажать «Заказать» и подтвердить заказ кнопкой «Да»")
    def confirm_order(self):
        self.click(Locators.ORDER_BUTTON)
        self.click(Locators.CONFIRM_BUTTON)
        self.wait.until(EC.invisibility_of_element_located(Locators.CONFIRM_BUTTON))

    @allure.step("Прочитать сообщение о результате заказа")
    def get_order_message(self):
        return self.visible_element(Locators.SUCCESS_MESSAGE).text
