from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import BASE_URL


class LoginPage(BasePage):

    email_input = (By.XPATH, "//input[@placeholder='Enter email']")
    password_input = (By.XPATH, "//input[@placeholder='Enter password']")
    login_button = (By.XPATH, "//button[contains(text(),'Sign In')]")

    def open(self):
        self.driver.get(BASE_URL)

    def login(self, email, password):

        self.type(self.email_input, email)
        self.type(self.password_input, password)
        self.click(self.login_button)