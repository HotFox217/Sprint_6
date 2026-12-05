import allure
import pytest

from data import ORDER_CASES, ORDER_SUCCESS_TITLE, delivery_date_in
from pages.order_page import OrderPage


@allure.feature("Оформление заказа")
class TestOrder:
    @pytest.mark.parametrize("position, customer, days_ahead, period, color, comment", ORDER_CASES)
    @allure.title("Успешный заказ через кнопку «Заказать» ({position})")
    def test_order_created(
        self, main_page, driver, position, customer, days_ahead, period, color, comment
    ):
        delivery_date = delivery_date_in(days_ahead)
        main_page.start_order(position)
        order_page = OrderPage(driver)
        order_page.fill_customer(**customer)
        order_page.fill_rental(delivery_date, period, color, comment)
        order_page.confirm_order()

        message = order_page.get_order_message()
        assert message.splitlines()[0] == ORDER_SUCCESS_TITLE, message
