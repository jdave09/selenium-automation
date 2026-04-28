from selenium.webdriver.common.by import By
from utils.wait_utils import wait_for_element

class LoginPage:
    def __init__(self, driver):
        self.driver = driver


    username = (By.ID, "login-username")
    password = (By.ID, "login-password")
    login_btn = (By.CSS_SELECTOR, "button[type='submit']")

    def login(self, user, pwd):
        wait_for_element(self.driver, self.username).send_keys(user)
        wait_for_element(self.driver, self.password).send_keys(pwd)
        wait_for_element(self.driver, self.login_btn).click()