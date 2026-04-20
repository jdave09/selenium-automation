from pages.login_page import LoginPage
from utils.config_reader import get_config
# from utils.screenshot import take_screenshot

def test_valid_login(driver):
    config = get_config()
    driver.get(config["base_url"] + "/login")

    login = LoginPage(driver)

    login.login("tomsmith", "SuperSecretPassword!")

    assert "secure area" in driver.page_source.lower()