from selenium.webdriver.common.by import By
from .base_page import BasePage

class AuthPage(BasePage):
    # Locators
    EMAIL_INPUT = (By.ID, "email")
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "confirmPassword")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Login')]")
    REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Register')]")
    TO_REGISTER_LINK = (By.LINK_TEXT, "Register here")
    TO_LOGIN_LINK = (By.LINK_TEXT, "Login here")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".alert-error") 

    def __init__(self, driver, base_url):
        super().__init__(driver)
        self.base_url = base_url

    def navigate_to_login(self):
        self.driver.get(f"{self.base_url}/login")

    def navigate_to_register(self):
        self.driver.get(f"{self.base_url}/register")

    def login(self, email_or_username, password):
        self.enter_text(self.USERNAME_INPUT, email_or_username)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)

    def register(self, email, username, password):
        self.enter_text(self.USERNAME_INPUT, username)
        self.enter_text(self.EMAIL_INPUT, email)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.enter_text(self.CONFIRM_PASSWORD_INPUT, password)
        self.click_element(self.REGISTER_BUTTON)

    def get_error_message(self):
        if self.is_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None
