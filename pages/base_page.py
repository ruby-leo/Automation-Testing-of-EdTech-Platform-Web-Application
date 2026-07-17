from selenium.common import TimeoutException, ElementClickInterceptedException, StaleElementReferenceException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

"""
BasePage acts as the parent class for all Page Objects in the framework.
It centralizes the WebDriver instance and common wait utilities.
"""
class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def get_web_driver_wait(self):
        return WebDriverWait(self.driver, self.driver.explicit_wait)

    def enter_text(self, locator, text):
        try:
            element = self.get_web_driver_wait().until(
                EC.visibility_of_element_located(locator))
            if text:
                element.clear()
                element.send_keys(text)
        except TimeoutException:
            print(f"Timed out: Element with locator: {locator} is not visible or disabled")
            raise

    def click(self, locator):
        def click_action(driver):
            try:
                element = EC.element_to_be_clickable(locator)(driver)
                if element:
                    element.click()
                    return True
            except (ElementClickInterceptedException, StaleElementReferenceException):
                return False
            return False

        try:
            self.get_web_driver_wait().until(click_action)
        except TimeoutException:
            print(f"Timed out: Element located at {locator} was not clickable")
            raise

    def is_displayed(self, locator):
        try:
            self.get_web_driver_wait().until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            print(f"Timed out: Element located at {locator} not displayed")
            return False

    def is_not_displayed(self, locator):
        try:
            self.get_web_driver_wait().until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            print(f"Timed out: Element located at {locator} is still displayed")
            return False

    def does_url_contain(self, expected_text):
        try:
            self.get_web_driver_wait().until(EC.url_contains(expected_text))
            return True
        except TimeoutException:
            actual_url = self.driver.current_url
            print(f"Timed out: URL doesn't contain the expected text: {expected_text}. Actual URL was: '{actual_url}'")
            return False
    def does_title_contain(self, expected_text):
        try:
            self.get_web_driver_wait().until(EC.title_contains(expected_text))
            return True
        except TimeoutException:
            actual_title = self.driver.title
            print(f"Timed out: URL doesn't contain the expected text: {expected_text}. Actual URL was: '{actual_title}'")
            return False
    def get_current_url(self):
        return self.driver.current_url

    def navigate_to(self, base_url, sub_url):
        base_url = base_url.rstrip('/')
        sub_url = sub_url.lstrip('/')
        full_url = f"{base_url}/{sub_url}" if sub_url else base_url
        self.driver.get(full_url)