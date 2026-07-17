from os import login_tty

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    # Static Locators
    login_btn = (By.ID, "login-btn")
    sign_up_btn = (By.XPATH,"(//button[contains(normalize-space(text()),'Sign up')])[1]" )
    gravator_logo = (By.XPATH, "(//div[contains(@class, 'gravatar-wrap')])[1]")
    chatbot_btn = (By.ID, "zs_fl_chat")
    logout_btn = (By.XPATH, "(//p[text()='Sign Out'])[1]")

    # Dynamic Locator factory
    MENU_ITEM_LOCATOR = lambda item_name: (By.XPATH, f"//p[contains(@class, 'leading-6') and text()='{item_name}']")

    def is_login_btn_displayed(self):
        return self.is_displayed(self.login_btn)

    def is_sign_up_btn_displayed(self):
        return self.is_displayed(self.sign_up_btn)

    def is_gravatar_logo_displayed(self):
        return self.is_displayed(self.gravator_logo)

    def is_gravatar_logo_not_displayed(self):
        return self.is_not_displayed(self.gravator_logo)

    def is_menu_item_displayed(self, item_name):
            locator = HomePage.MENU_ITEM_LOCATOR(item_name)
            return self.is_displayed(locator)

    def is_chatbot_displayed(self):
        return self.is_displayed(self.chatbot_btn)

    def perform_logout(self):
        self.click(self.gravator_logo)
        self.click(self.logout_btn)