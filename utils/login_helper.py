from selenium.webdriver.common.by import By
from utils.config_reader import get_config
import json
def login(driver, base_url, username, password):
    config = get_config("bsandboxprosolutions")
    
    driver.get(config["base_url"] + "/login")  # Ensure config is loaded

    with open("test_data/login_data.json") as f:
        login_data = json.load(f) 
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button").click()