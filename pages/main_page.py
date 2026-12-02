import allure
from selenium.webdriver.support import expected_conditions as EC

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    URL = "https://qa-scooter.education-services.ru/"
    ORDER_BUTTONS = {
        "верхняя": MainPageLocators.TOP_ORDER_BUTTON,
        "нижняя": MainPageLocators.BOTTOM_ORDER_BUTTON,
    }

    @allure.step("Открыть главную страницу «Самоката»")
    def open(self):
        self.driver.get(self.URL)

    @allure.step("Нажать «Заказать» ({position} кнопка)")
    def start_order(self, position):
        button = self.ORDER_BUTTONS[position]
        self.scroll_to(button)
        self.click(button)

    @allure.step("Проверить, раскрыт ли вопрос «{question}»")
    def is_question_expanded(self, question):
        button = self.visible_element(MainPageLocators.question(question))
        return button.get_attribute("aria-expanded") == "true"

    @allure.step("Раскрыть вопрос «{question}» и прочитать его ответ")
    def open_question(self, question):
        locator = MainPageLocators.question(question)
        self.scroll_to(locator)
        panel_id = self.visible_element(locator).get_attribute("aria-controls")
        self.click(locator)
        return self.visible_element(MainPageLocators.answer(panel_id)).text

    @allure.step("Проверить адрес главной страницы и раздел вопросов")
    def is_open(self):
        self.wait.until(EC.url_to_be(self.URL))
        return self.visible_element(MainPageLocators.FAQ_TITLE).is_displayed()
