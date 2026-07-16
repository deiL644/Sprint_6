import allure
import pytest

from data import BASE_URL, ORDER_DATA
from pages.home_page import HomePage
from pages.order_page import OrderPage


@allure.suite("Заказ самоката")
@allure.feature("Позитивный сценарий заказа")
@allure.link(BASE_URL, name="Учебный сервис Яндекс.Самокат")
class TestOrder:
    @allure.title("Можно оформить заказ через верхнюю кнопку Заказать")
    @allure.description(
        "Открываем главную страницу, переходим к заказу через верхнюю кнопку, "
        "заполняем форму и проверяем сообщение об успешном создании заказа."
    )
    @pytest.mark.parametrize("order_data", ORDER_DATA)
    def test_create_order_from_top_button(self, driver, order_data):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)
        home_page.open_home_page()

        home_page.click_top_order_button()
        order_page.create_order(order_data)

        assert order_page.is_success_modal_visible()

    @allure.title("Можно перейти к оформлению заказа через нижнюю кнопку Заказать")
    @allure.description(
        "Открываем главную страницу, переходим к заказу через нижнюю кнопку, "
        "заполняем форму и проверяем сообщение об успешном создании заказа."
    )
    def test_create_order_from_bottom_button(self, driver):
        home_page = HomePage(driver)
        order_page = OrderPage(driver)
        home_page.open_home_page()

        home_page.click_bottom_order_button()
        order_page.create_order(ORDER_DATA[0])

        assert order_page.is_success_modal_visible()
