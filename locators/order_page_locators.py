from selenium.webdriver.common.by import By


class OrderPageLocators:
    FIRST_NAME = (By.CSS_SELECTOR, "input[placeholder='* Имя']")
    LAST_NAME = (By.CSS_SELECTOR, "input[placeholder='* Фамилия']")
    ADDRESS = (By.CSS_SELECTOR, "input[placeholder^='* Адрес']")
    METRO = (By.CSS_SELECTOR, "input[placeholder='* Станция метро']")
    PHONE = (By.CSS_SELECTOR, "input[placeholder^='* Телефон']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    DELIVERY_DATE = (By.CSS_SELECTOR, "input[placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD = (By.CLASS_NAME, "Dropdown-control")
    COMMENT = (By.CSS_SELECTOR, "input[placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (
        By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']"
    )
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Да']")
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader')]")

    @staticmethod
    def station(name):
        return By.XPATH, f"//*[@role='menuitem']//button[normalize-space()='{name}']"

    @staticmethod
    def rental_option(period):
        return By.XPATH, f"//*[@role='option' and normalize-space()='{period}']"

    @staticmethod
    def scooter_color(color):
        return By.XPATH, f"//label[normalize-space()='{color}']"
