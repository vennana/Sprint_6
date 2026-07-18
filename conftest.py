import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from data import Urls


@pytest.fixture(scope="class")
def driver():
    options = webdriver.FirefoxOptions()

    service = Service(GeckoDriverManager().install())
    
    driver = webdriver.Firefox(service=service, options=options)
    driver.maximize_window()
    driver.get(Urls.get_main_page())
    
    yield driver
    
    driver.quit()