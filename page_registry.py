from pages.home_page import HomePage
from pages.login_page import LoginPage

# Centralized factory for lazy-loading;
# Register all new pages here to make them accessible across tests using the 'pages' fixture.
class PageRegistry:
    def __init__(self, driver):
        self.driver = driver
        self._login_page = None
        self._home_page = None

    @property
    def login_page(self):
        if not self._login_page:
            self._login_page = LoginPage(self.driver)
        return self._login_page

    @property
    def home_page(self):
        if not self._home_page:
            self._home_page = HomePage(self.driver)
        return self._home_page