import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Urls, OrderData


class TestOrder:
    @classmethod
    def setup_class(cls):
        print("\nНачало выполнения тестов для заказа самоката")
        cls.order_sets = OrderData.get_all_order_sets()
        print(f"Всего наборов данных для тестирования: {len(cls.order_sets)}")
        print(f"Точек входа: верхняя и нижняя кнопки 'Заказать'")
    
    @classmethod
    def teardown_class(cls):
        print("\nЗавершение выполнения тестов для заказа самоката")
    
    @pytest.fixture(autouse=True)
    def setup_method(self, driver):
        self.main_page = MainPage(driver)
        self.order_page = OrderPage(driver)
        self.main_page.close_cookie_banner()
    
    @pytest.mark.parametrize("order_set_index", [0, 1])
    @pytest.mark.parametrize("button_location", ["top", "bottom"])
    def test_order_positive_scenario(self, driver, order_set_index, button_location):
        order_data = OrderData.get_order_data(order_set_index)
        
        if button_location == "top":
            self.main_page.click_order_button_top()
            print(f"\nНажата верхняя кнопка 'Заказать'")
        else:
            self.main_page.scroll_to_faq_section()
            self.main_page.click_order_button_bottom()
            print(f"\nНажата нижняя кнопка 'Заказать'")
        
        assert self.order_page.is_order_page_loaded(), "Страница заказа не загрузилась после нажатия кнопки"
        print(f"Страница заказа загружена")
        
        print(f"Заполнение формы заказа для набора данных #{order_set_index + 1}")
        success = self.order_page.create_order(order_data)
        
        assert success, "Всплывающее окно с подтверждением заказа не появилось"
        print(f"Всплывающее окно с подтверждением появилось")
        
        success_message = self.order_page.get_success_message()
        expected_message = OrderData.get_success_message()
        assert expected_message in success_message, f"Ожидалось сообщение '{expected_message}', получено '{success_message}'"
        print(f"Сообщение об успешном заказе: '{success_message}'")
        
        print(f"\nЗаказ успешно создан!")
        print(f"Набор данных: #{order_set_index + 1}")
        print(f"Имя: {order_data['name']} {order_data['surname']}")
        print(f"Точка входа: {'верхняя' if button_location == 'top' else 'нижняя'} кнопка")

    def test_scooter_logo_redirects_to_main_page(self, driver):
        self.main_page.click_order_button_top()
        assert self.order_page.is_order_page_loaded(), "Страница заказа не загрузилась"
        
        order_url = driver.current_url
        print(f"Текущий URL (страница заказа): {order_url}")
        
        self.main_page.click_logo_scooter()
        
        current_url = driver.current_url
        expected_url = Urls.get_main_page()
        assert current_url == expected_url, f"Ожидался URL {expected_url}, получен {current_url}"
        
        print(f"Клик по логотипу 'Самоката' перенаправляет на главную страницу")
        print(f"Новый URL: {current_url}")
    
    def test_yandex_logo_opens_dzen_in_new_window(self, driver):
        self.main_page.click_logo_yandex()
        
        self.main_page.switch_to_new_window()
        
        current_url = driver.current_url
        expected_url = "https://ya.ru/"
        assert expected_url in current_url, f"Ожидался URL содержащий {expected_url}, получен {current_url}"
        
        print(f"Клик по логотипу 'Яндекса' открывает Дзен в новом окне")
        print(f"URL нового окна: {current_url}")
 
        driver.close()
        self.main_page.switch_to_main_window()
        print(f"Новое окно закрыто, возврат на главную страницу")
    
    def test_yandex_logo_opens_dzen_from_order_page(self, driver):
        self.main_page.click_order_button_top()
        assert self.order_page.is_order_page_loaded(), "Страница заказа не загрузилась"

        self.main_page.click_logo_yandex()

        self.main_page.switch_to_new_window()

        current_url = driver.current_url
        expected_url = "https://ya.ru/"
        assert expected_url in current_url, f"Ожидался URL содержащий {expected_url}, получен {current_url}"
        
        print(f"Клик по логотипу 'Яндекса' со страницы заказа открывает Дзен")
        print(f"URL нового окна: {current_url}")

        driver.close()
        self.main_page.switch_to_main_window()
        print(f"Новое окно закрыто, возврат на страницу заказа")