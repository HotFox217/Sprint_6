import allure
import pytest

from data import FAQ, FAQ_IDS


@allure.feature("Вопросы о важном")
class TestFaq:
    @pytest.mark.parametrize(
        "question, expected_answer", FAQ,
        ids=FAQ_IDS,
    )
    @allure.title("Вопрос «{question}» раскрывает соответствующий ответ")
    def test_question_opens_its_answer(self, main_page, question, expected_answer):
        answer = main_page.open_question(question)
        assert answer == expected_answer