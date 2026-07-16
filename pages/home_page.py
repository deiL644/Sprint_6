import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from data import BASE_URL
from locators.home_page_locators import HomePageLocators
from pages.base_page import BasePage


class HomePage(BasePage):
    def open_home_page(self):
        with allure.step("Открыть главную страницу"):
            self.open(BASE_URL)
            self.accept_cookies()

    def accept_cookies(self):
        with allure.step("Принять cookies, если баннер отображается"):
            self.click_if_present(HomePageLocators.COOKIE_ACCEPT_BUTTON)

    def click_top_order_button(self):
        with allure.step("Нажать верхнюю кнопку Заказать"):
            self.click(HomePageLocators.TOP_ORDER_BUTTON)

    def click_bottom_order_button(self):
        with allure.step("Нажать нижнюю кнопку Заказать"):
            self.scroll_to(HomePageLocators.BOTTOM_ORDER_BUTTON)
            self.click(HomePageLocators.BOTTOM_ORDER_BUTTON)

    def open_faq_answer(self, question_number):
        with allure.step(f"Открыть ответ на вопрос FAQ #{question_number + 1}"):
            question = (By.ID, f"accordion__heading-{question_number}")
            self.scroll_to(HomePageLocators.FAQ_SECTION)
            self.js_click(question)

    def get_faq_answer_text(self, question_number):
        answer = (By.ID, f"accordion__panel-{question_number}")
        return self.text_of(answer)

    def click_scooter_logo(self):
        with allure.step("Нажать на логотип Самоката"):
            self.click(HomePageLocators.SCOOTER_LOGO)

    def click_yandex_logo(self):
        with allure.step("Нажать на логотип Яндекса"):
            self.click(HomePageLocators.YANDEX_LOGO)

    def wait_home_url(self):
        with allure.step("Дождаться главной страницы Самоката"):
            self.wait.until(EC.url_to_be(BASE_URL))

    def is_home_url_opened(self):
        with allure.step("Проверить, что открыта главная страница Самоката"):
            return self.driver.current_url == BASE_URL

    def wait_yandex_url(self):
        with allure.step("Дождаться открытия главной страницы Яндекса"):
            self.wait.until(EC.url_contains("ya.ru"))

    def is_yandex_url_opened(self):
        with allure.step("Проверить, что открыта главная страница Яндекса"):
            return "ya.ru" in self.driver.current_url

    def switch_to_new_window(self):
        self.wait.until(EC.number_of_windows_to_be(2))
        self.driver.switch_to.window(self.driver.window_handles[-1])
