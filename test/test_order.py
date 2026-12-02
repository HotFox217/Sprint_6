from datetime import date, timedelta

import allure
import pytest

from pages.order_page import OrderPage


ORDER_CASES = [
    pytest.param(
        "верхняя",
        {
            "first_name": "Анна",
            "last_name": "Тестова",
            "address": "Тестовая улица, 10",
            "metro": "Сокол",
            "phone": "70000000001",
        },
        1, "сутки", "чёрный жемчуг", "Позвоните у подъезда",
        id="top-button",
    ),
    pytest.param(
        "нижняя",
        {
            "first_name": "Иван",
            "last_name": "Примеров",
            "address": "Учебный переулок, 12",
            "metro": "Сокольники",
            "phone": "70000000002",
        },
        3, "трое суток", "серая безысходность", "Встречу у ворот",
        id="bottom-button",
    ),
]


@allure.feature("Оформление заказа")
class TestOrder:
    @pytest.mark.parametrize("position, customer, days_ahead, period, color, comment", ORDER_CASES)
    @allure.title("Успешный заказ через кнопку «Заказать» ({position})")
    def test_order_created(
        self, main_page, driver, position, customer, days_ahead, period, color, comment
    ):
        delivery_date = (date.today() + timedelta(days=days_ahead)).strftime("%d.%m.%Y")
        main_page.start_order(position)
        order_page = OrderPage(driver)
        order_page.fill_customer(**customer)
        order_page.fill_rental(delivery_date, period, color, comment)
        order_page.confirm_order()

        message = order_page.get_order_message()
        assert message.splitlines()[0] == "Заказ оформлен", message
