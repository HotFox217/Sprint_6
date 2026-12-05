from selenium.webdriver.common.by import By


class MainPageLocators:
    TOP_ORDER_BUTTON = (
        By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']"
    )
    BOTTOM_ORDER_BUTTON = (
        By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']"
    )
    FAQ_TITLE = (By.XPATH, "//*[text()='Вопросы о важном']")

    @staticmethod
    def question(text):
        return By.XPATH, f"//*[@role='button' and normalize-space()='{text}']"

    @staticmethod
    def answer(panel_id):
        return By.ID, panel_id
