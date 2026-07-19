from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Ожидание видимости элемента")
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Ожидание кликабельности элемента")
    def wait_for_element_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Ожидание присутствия элемента")
    def wait_for_element_present(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    @allure.step("Прокрутка к элементу")
    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    @allure.step("Прокрутка к элементу с центрированием")
    def scroll_to_element_center(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Переключение на новое окно")
    def switch_to_new_window(self, timeout=10):
        original_window = self.driver.current_window_handle
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.window_handles) > 1
        )
        for window_handle in self.driver.window_handles:
            if window_handle != original_window:
                self.driver.switch_to.window(window_handle)
                WebDriverWait(self.driver, timeout).until(
                    lambda d: d.current_url != "about:blank"
                )
                break

    @allure.step("Переключение на главное окно")
    def switch_to_main_window(self):
        self.driver.switch_to.window(self.driver.window_handles[0])

    @allure.step("Ввод текста с подтверждением Enter")
    def type_and_confirm_with_enter(self, element, text):
        """Ввести текст в поле и подтвердить нажатием Enter"""
        element.clear()
        element.send_keys(text)
        ActionChains(self.driver).send_keys(Keys.RETURN).perform()

    @allure.step("Закрытие cookie баннера")
    def close_cookie_banner(self):
        from selenium.webdriver.common.by import By
        try:
            cookie_button = self.wait_for_element_clickable(
                (By.XPATH, "//button[contains(@class, 'App_CookieButton__')]")
            )
            cookie_button.click()
        except:
            pass