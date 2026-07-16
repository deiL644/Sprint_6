import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    def fill_customer_info(self, order_data):
        with allure.step("Заполнить данные клиента"):
            self.fill(OrderPageLocators.FIRST_NAME, order_data["first_name"])
            self.fill(OrderPageLocators.LAST_NAME, order_data["last_name"])
            self.fill(OrderPageLocators.ADDRESS, order_data["address"])
            self.select_metro_station(order_data["metro"])
            self.fill(OrderPageLocators.PHONE, order_data["phone"])
            self.click(OrderPageLocators.NEXT_BUTTON)

    def fill_rent_info(self, order_data):
        with allure.step("Заполнить данные аренды"):
            self.fill(OrderPageLocators.DELIVERY_DATE, order_data["date"])
            self.driver.find_element(*OrderPageLocators.DELIVERY_DATE).send_keys(Keys.ENTER)
            self.select_rent_period(order_data["rent_period"])
            self.select_color(order_data["color"])
            self.fill(OrderPageLocators.COMMENT, order_data["comment"])

    def submit_order(self):
        with allure.step("Подтвердить заказ"):
            self.click(OrderPageLocators.ORDER_BUTTON)
            self.click(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    def is_success_modal_visible(self):
        with allure.step("Проверить окно успешного создания заказа"):
            return self.is_visible(OrderPageLocators.SUCCESS_MODAL)

    def create_order(self, order_data):
        self.fill_customer_info(order_data)
        self.fill_rent_info(order_data)
        self.submit_order()

    def select_metro_station(self, station_name):
        self.fill(OrderPageLocators.METRO_STATION, station_name)
        station = (By.XPATH, f"//div[contains(@class, 'select-search__select')]//div[text()='{station_name}']")
        self.click(station)

    def select_rent_period(self, rent_period):
        self.click(OrderPageLocators.RENT_PERIOD)
        option = (By.XPATH, f"//div[contains(@class, 'Dropdown-option') and text()='{rent_period}']")
        self.click(option)

    def select_color(self, color):
        color_locator = (By.ID, color)
        self.click(color_locator)
