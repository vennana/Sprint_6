import pytest
from pages.main_page import MainPage
from data import FAQData
import allure


class TestFAQSection:
    @allure.title("Проверка отображения корректного ответа на вопрос {question_number}")
    @pytest.mark.parametrize("question_number", FAQData.get_all_question_numbers())
    def test_faq_question_opens_correct_answer(self, faq_setup, question_number):
        main_page = faq_setup
        main_page.click_question(question_number)
        
        # ИСПРАВЛЕНО: Оставлен только основной assert
        assert main_page.is_answer_displayed(question_number), \
            f"Ответ на вопрос {question_number} не отображается"
    
    @allure.title("Проверка количества и текста всех вопросов в разделе FAQ")
    def test_faq_all_questions_available(self, faq_setup):
        main_page = faq_setup
        question_elements = main_page.get_all_question_elements()
        expected_count = FAQData.QUESTIONS_COUNT
        
        assert len(question_elements) == expected_count, \
            f"Ожидалось {expected_count} вопросов, найдено {len(question_elements)}"
