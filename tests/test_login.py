from pages.login_page import LoginPage
from utils.config_reader import get_config
import json
# from utils.screenshot import take_screenshot

def test_valid_login(driver):
    config = get_config("bsandboxprosolutions")
    
    driver.get(config["base_url"] + "/login")

    with open("test_data/login_data.json") as f:
        login_data = json.load(f)   

    login = LoginPage(driver)

    login_data = login_data["nurseryTeacher_user"]

    login.login(login_data["username"], login_data["password"])


