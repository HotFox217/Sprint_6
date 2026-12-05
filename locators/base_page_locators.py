from selenium.webdriver.common.by import By


class BasePageLocators:
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    SCOOTER_LOGO = (By.XPATH, "//a[img[@alt='Scooter']]")
    YANDEX_LOGO = (By.XPATH, "//a[img[@alt='Yandex']]")
