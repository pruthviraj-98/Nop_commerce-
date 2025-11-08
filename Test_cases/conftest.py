import pytest
from selenium import webdriver



@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.get("https://admin-demo.nopcommerce.com/")
    driver.maximize_window()
    return driver