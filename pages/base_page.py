from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BasePage:
    
    COOKIE_BANNER = (By.ID, "rcc-confirm-button")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def close_cookie_banner(self):
        try:
            cookie_button = self.wait.until(
                EC.element_to_be_clickable(self.COOKIE_BANNER)
            )
            cookie_button.click()
        except:
            pass
    
    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
    
    def wait_for_element_visible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def wait_for_element_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    def get_current_url(self):
        return self.driver.current_url
    
    def switch_to_new_window(self):
        windows = self.driver.window_handles
        if len(windows) > 1:
            self.driver.switch_to.window(windows[-1])
            return True
        return False
    
    def switch_to_main_window(self):
        windows = self.driver.window_handles
        if windows:
            self.driver.switch_to.window(windows[0])
            return True
        return False