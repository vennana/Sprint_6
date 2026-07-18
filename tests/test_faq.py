import pytest
from pages.main_page import MainPage
from data import FAQData


class TestFAQSection:
    @classmethod
    def setup_class(cls):
        print("\nНачало выполнения тестов для раздела 'Вопросы о важном'")
        cls.faq_data = FAQData()
        cls.question_numbers = cls.faq_data.get_all_question_numbers()
        print(f"Всего вопросов для проверки: {len(cls.question_numbers)}")
    
    @classmethod
    def teardown_class(cls):
        print("\nЗавершение выполнения тестов для раздела 'Вопросы о важном'")
    
    @pytest.fixture(autouse=True)
    def setup_method(self, driver):
        self.main_page = MainPage(driver)
        self.main_page.close_cookie_banner()
        self.main_page.scroll_to_faq_section()
        import time
        time.sleep(1)
    
    @pytest.mark.parametrize("question_number", FAQData.get_all_question_numbers())
    def test_faq_question_opens_correct_answer(self, question_number):
        self.main_page.click_question(question_number)
        
        assert self.main_page.is_answer_displayed(question_number), \
            f"Ответ на вопрос {question_number} не отображается"
        
        actual_answer = self.main_page.get_answer_text(question_number)
        expected_answer = FAQData.get_answer(question_number)
        
        assert actual_answer == expected_answer, \
            f"Для вопроса {question_number} ожидался ответ:\n{expected_answer}\n" \
            f"Фактический ответ:\n{actual_answer}"
    
    def test_faq_all_questions_available(self):
        question_elements = self.main_page.get_all_question_elements()
        expected_count = FAQData.QUESTIONS_COUNT
        assert len(question_elements) == expected_count, \
            f"Ожидалось {expected_count} вопросов, найдено {len(question_elements)}"
        
        for i, element in enumerate(question_elements):
            actual_text = element.text.strip()
            expected_text = FAQData.get_question(i)
            assert actual_text == expected_text, \
                f"Для вопроса {i} ожидался текст:\n{expected_text}\n" \
                f"Фактический текст:\n{actual_text}"
    
    def test_faq_answers_unique(self):
        answers = FAQData.get_all_answers()
        unique_answers = set(answers)
        assert len(unique_answers) == len(answers), \
            f"Обнаружены дублирующиеся ответы. Всего: {len(answers)}, уникальных: {len(unique_answers)}"
        