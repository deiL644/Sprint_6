import allure
import pytest

from data import BASE_URL, FAQ_DATA
from pages.home_page import HomePage


@allure.suite("Главная страница")
@allure.feature("Вопросы о важном")
@allure.link(BASE_URL, name="Учебный сервис Яндекс.Самокат")
class TestFaq:
    @allure.title("Текст ответа FAQ соответствует выбранному вопросу")
    @allure.description("Открываем вопрос в блоке FAQ и проверяем, что отображается ожидаемый текст ответа.")
    @pytest.mark.parametrize("question_number, expected_answer", FAQ_DATA)
    def test_faq_answer_text(self, driver, question_number, expected_answer):
        home_page = HomePage(driver)
        home_page.open_home_page()

        home_page.open_faq_answer(question_number)

        assert home_page.get_faq_answer_text(question_number) == expected_answer
