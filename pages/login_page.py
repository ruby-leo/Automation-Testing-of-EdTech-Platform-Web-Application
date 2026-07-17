from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    email_text_box = (By.ID, "email")
    password_text_box = (By.ID, "password")
    login_btn = (By.ID, "login-btn")
    error_msg = (By.XPATH, "//div[@class='invalid-feedback' and text()='Incorrect Email or Password']")
    blank_input_validation_error_msg = (By.XPATH, "//div[@class='invalid-feedback' and text()='Hey, Did you forgot your password? Try again.")

    def enter_email(self, email_address):
        self.enter_text(self.email_text_box, email_address)

    def enter_password(self, password):
        self.enter_text(self.password_text_box, password)

    def click_sign_in(self):
        self.click(self.login_btn)

    def perform_login(self, email_address, password):
        self.enter_email(email_address)
        self.enter_password(password)
        self.click_sign_in()

    def is_login_error_displayed(self):
        return self.is_displayed(self.error_msg)

    def is_validation_error_for_blank_credentials_displayed(self):
        return self.is_displayed(self.blank_input_validation_error_msg)