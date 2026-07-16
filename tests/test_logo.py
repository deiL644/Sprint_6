import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.home_page import HomePage


@allure.suite("Главная страница")
@allure.feature("Логотипы")
@allure.link(HomePage.URL, name="Учебный сервис Яндекс.Самокат")
class TestLogo:
    @allure.title("Клик по логотипу Самоката ведёт на главную страницу Самоката")
    @allure.description("Переходим на страницу заказа, кликаем по логотипу Самоката и проверяем возврат на главную.")
    def test_scooter_logo_opens_home_page(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_top_order_button()

        home_page.click_scooter_logo()

        home_page.wait_home_url()
        assert driver.current_url == HomePage.URL

    @allure.title("Клик по логотипу Яндекса открывает главную страницу Яндекса в новом окне")
    @allure.description("Кликаем по логотипу Яндекса и проверяем, что в новой вкладке открывается ya.ru.")
    def test_yandex_logo_opens_yandex_in_new_window(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()

        home_page.click_yandex_logo()
        home_page.switch_to_new_window()
        home_page.wait.until(EC.url_contains("ya.ru"))

        assert "ya.ru" in driver.current_url
