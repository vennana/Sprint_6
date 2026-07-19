from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure


class OrderPage(BasePage):
    ORDER_HEADER = (By.XPATH, "//div[contains(@class, 'Order_Header__BZXOb')]")
    INPUT_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    INPUT_SURNAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    INPUT_ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    INPUT_METRO = (By.XPATH, "//input[@placeholder='* Станция метро']")
    INPUT_PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    BUTTON_NEXT = (By.XPATH, "//button[text()='Далее']")
    
    INPUT_DELIVERY_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    DROPDOWN_RENTAL_PERIOD = (By.XPATH, "//div[contains(@class, 'Dropdown-control')]")
    CHECKBOX_COLOR_BLACK = (By.XPATH, "//input[@id='black']/..")
    CHECKBOX_COLOR_GREY = (By.XPATH, "//input[@id='grey']/..")
    INPUT_COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    BUTTON_ORDER = (By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']")
    
    POPUP_SUCCESS = (By.XPATH, "//div[contains(@class, 'Order_Modal__')]")
    POPUP_SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader__')]")
    
    METRO_OPTION_TEMPLATE = (By.XPATH, "//div[contains(@class, 'select-search__option') and contains(text(), '{metro}')]")
    
    RENTAL_PERIOD_OPTION_TEMPLATE = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and text()='{period}']")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    @allure.step("Проверка загрузки страницы заказа")
    def is_order_page_loaded(self):
        try:
            header = self.wait_for_element_visible(self.ORDER_HEADER)
            return header.is_displayed()
        except:
            return False
    
    @allure.step("Заполнение персональной информации: {name} {surname}")
    def fill_personal_info(self, name, surname, address, metro, phone):
        name_input = self.wait_for_element_clickable(self.INPUT_NAME)
        name_input.clear()
        name_input.send_keys(name)
        
        surname_input = self.wait_for_element_clickable(self.INPUT_SURNAME)
        surname_input.clear()
        surname_input.send_keys(surname)
        
        address_input = self.wait_for_element_clickable(self.INPUT_ADDRESS)
        address_input.clear()
        address_input.send_keys(address)
        
        metro_input = self.wait_for_element_clickable(self.INPUT_METRO)
        metro_input.click()
        metro_option_locator = (By.XPATH, f"//div[contains(@class, 'select-search__option') and contains(text(), '{metro}')]")
        metro_option = self.wait_for_element_clickable(metro_option_locator)
        metro_option.click()
        
        phone_input = self.wait_for_element_clickable(self.INPUT_PHONE)
        phone_input.clear()
        phone_input.send_keys(phone)
    
    @allure.step("Клик по кнопке 'Далее'")
    def click_next_button(self):
        button = self.wait_for_element_clickable(self.BUTTON_NEXT)
        button.click()
    
    @allure.step("Заполнение информации об аренде: {delivery_date}, {rental_period}")
    def fill_rental_info(self, delivery_date, rental_period, scooter_colors, comment=""):
        date_input = self.wait_for_element_clickable(self.INPUT_DELIVERY_DATE)
        date_input.clear()
        date_input.send_keys(delivery_date)
        date_input.send_keys("\n")
        
        self.select_rental_period(rental_period)
        self.select_scooter_colors(scooter_colors)
        
        if comment:
            comment_input = self.wait_for_element_clickable(self.INPUT_COMMENT)
            comment_input.clear()
            comment_input.send_keys(comment)
    
    @allure.step("Выбор периода аренды: {period}")
    def select_rental_period(self, period):
        dropdown = self.wait_for_element_clickable(self.DROPDOWN_RENTAL_PERIOD)
        dropdown.click()
        period_option_locator = (By.XPATH, f"//div[contains(@class, 'Dropdown-option') and text()='{period}']")
        period_option = self.wait_for_element_clickable(period_option_locator)
        period_option.click()
    
    @allure.step("Выбор цвета самоката: {colors}")
    def select_scooter_colors(self, colors):
        if "black" in colors:
            checkbox = self.wait_for_element_clickable(self.CHECKBOX_COLOR_BLACK)
            checkbox.click()
        if "grey" in colors:
            checkbox = self.wait_for_element_clickable(self.CHECKBOX_COLOR_GREY)
            checkbox.click()
    
    @allure.step("Клик по кнопке 'Заказать'")
    def click_order_button(self):
        button = self.wait_for_element_clickable(self.BUTTON_ORDER)
        button.click()
    
    @allure.step("Проверка отображения popup с подтверждением")
    def is_success_popup_displayed(self):
        try:
            popup = self.wait_for_element_visible(self.POPUP_SUCCESS, timeout=5)
            return popup.is_displayed()
        except:
            return False
    
    @allure.step("Получение сообщения об успешном заказе")
    def get_success_message(self):
        message_element = self.wait_for_element_visible(self.POPUP_SUCCESS_MESSAGE)
        return message_element.text.strip()
    
    @allure.step("Создание заказа с данными: {order_data}")
    def create_order(self, order_data):
        self.fill_personal_info(
            order_data["name"],
            order_data["surname"],
            order_data["address"],
            order_data["metro_station"],
            order_data["phone"]
        )
        self.click_next_button()
        self.fill_rental_info(
            order_data["delivery_date"],
            order_data["rental_period"],
            order_data["scooter_color"],
            order_data.get("comment", "")
        )
        self.click_order_button()
        return self.is_success_popup_displayed()