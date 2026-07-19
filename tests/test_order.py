import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Urls, OrderData
import allure


class TestOrder:
    @allure.title("Позитивный сценарий заказа через верхнюю кнопку, набор данных {order_set_index}")
    @pytest.mark.parametrize("order_set_index", [0, 1])
    def test_order_positive_scenario_top_button(self, driver, main_page, order_page, order_set_index):
        order_data = OrderData.ORDER_SETS[order_set_index]
        
        main_page.click_order_button_top()
        assert order_page.is_order_page_loaded(), "Страница заказа не загрузилась после нажатия кнопки"
        
        success = order_page.create_order(order_data)
        assert success, "Всплывающее окно с подтверждением заказа не появилось"
        
        success_message = order_page.get_success_message()
        assert OrderData.SUCCESS_MESSAGE in success_message, \
            f"Ожидалось сообщение '{OrderData.SUCCESS_MESSAGE}', получено '{success_message}'"
    
    @allure.title("Позитивный сценарий заказа через нижнюю кнопку, набор данных {order_set_index}")
    @pytest.mark.parametrize("order_set_index", [0, 1])
    def test_order_positive_scenario_bottom_button(self, driver, main_page, order_page, order_set_index):
        order_data = OrderData.ORDER_SETS[order_set_index]
        
        main_page.scroll_to_faq_section()
        main_page.click_order_button_bottom()
        assert order_page.is_order_page_loaded(), "Страница заказа не загрузилась после нажатия кнопки"
        
        success = order_page.create_order(order_data)
        assert success, "Всплывающее окно с подтверждением заказа не появилось"
        
        success_message = order_page.get_success_message()
        assert OrderData.SUCCESS_MESSAGE in success_message, \
            f"Ожидалось сообщение '{OrderData.SUCCESS_MESSAGE}', получено '{success_message}'"
    
    @allure.title("Проверка перехода на главную страницу по клику на логотип 'Самокат'")
    def test_scooter_logo_redirects_to_main_page(self, driver, main_page, order_page):
        main_page.click_order_button_top()
        assert order_page.is_order_page_loaded(), "Страница заказа не загрузилась"
        
        order_url = main_page.get_current_url()
        
        main_page.click_logo_scooter()
        
        current_url = main_page.get_current_url()
        expected_url = Urls.get_main_page()
        assert current_url == expected_url, f"Ожидался URL {expected_url}, получен {current_url}"
    
    @allure.title("Проверка открытия Дзен в новом окне по клику на логотип 'Яндекс'")
    def test_yandex_logo_opens_dzen_in_new_window(self, driver, main_page):
        main_page.click_logo_yandex()
        main_page.switch_to_new_window()
        
        current_url = main_page.get_current_url()
        expected_url = "https://ya.ru/"
        assert expected_url in current_url, f"Ожидался URL содержащий {expected_url}, получен {current_url}"
        
        driver.close()
        main_page.switch_to_main_window()
    
    @allure.title("Проверка открытия Дзен в новом окне со страницы заказа")
    def test_yandex_logo_opens_dzen_from_order_page(self, driver, main_page, order_page):
        main_page.click_order_button_top()
        assert order_page.is_order_page_loaded(), "Страница заказа не загрузилась"
        
        main_page.click_logo_yandex()
        main_page.switch_to_new_window()
        
        current_url = main_page.get_current_url()
        expected_url = "https://ya.ru/"
        assert expected_url in current_url, f"Ожидался URL содержащий {expected_url}, получен {current_url}"
        
        driver.close()
        main_page.switch_to_main_window()