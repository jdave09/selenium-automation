import pytest
from utils.login_helper import login
from selenium import webdriver

@pytest.fixture
def logged_in():
    driver = webdriver.Chrome()

    login(driver, "user", "pass")

    yield driver

    driver.quit()