from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class MainPage(BasePage):
    FAQ_SECTION = (By.XPATH, "//div[contains(@class, 'Home_FourPart__1uthg')]")
    
    ORDER_BUTTON_TOP = (By.XPATH, "//div[contains(@class, 'Header_Nav__AGCXC')]//button[text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class, 'Home_FinishButton__1_cWm')]//button[text()='Заказать']")
    
    LOGO_SCOOTER = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter__3lsAR')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex__3TSOI')]")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def scroll_to_faq_section(self):
        faq_section = self.driver.find_element(*self.FAQ_SECTION)
        self.scroll_to_element(faq_section)
        self.wait.until(lambda d: faq_section.is_displayed())
    
    def get_question_locator(self, number):
        return (By.XPATH, f"//div[@id='accordion__heading-{number}']")
    
    def get_answer_locator(self, number):
        return (By.XPATH, f"//div[@id='accordion__panel-{number}']")
    
    def click_question(self, question_number):
        question_locator = self.get_question_locator(question_number)
        question = self.wait_for_element_clickable(question_locator)
        self.scroll_to_element(question)
        question.click()
        self.wait.until(
            EC.visibility_of_element_located(self.get_answer_locator(question_number))
        )
    
    def get_answer_text(self, question_number):
        answer_locator = self.get_answer_locator(question_number)
        answer_element = self.driver.find_element(*answer_locator)
        return answer_element.text.strip()
    
    def is_answer_displayed(self, question_number):
        answer_locator = self.get_answer_locator(question_number)
        answer_element = self.driver.find_element(*answer_locator)
        return answer_element.is_displayed()
    
    def get_all_question_elements(self):
        questions = []
        from data.faq_data import FAQData
        for i in range(FAQData.QUESTIONS_COUNT):
            locator = self.get_question_locator(i)
            element = self.driver.find_element(*locator)
            questions.append(element)
        return questions
    
    def click_order_button_top(self):
        button = self.wait_for_element_clickable(self.ORDER_BUTTON_TOP)
        self.scroll_to_element(button)
        button.click()
    
    def click_order_button_bottom(self):
        button = self.wait_for_element_clickable(self.ORDER_BUTTON_BOTTOM)
        self.scroll_to_element(button)
        button.click()
    
    def click_logo_scooter(self):
        logo = self.wait_for_element_clickable(self.LOGO_SCOOTER)
        logo.click()
    
    def click_logo_yandex(self):
        logo = self.wait_for_element_clickable(self.LOGO_YANDEX)
        logo.click()
