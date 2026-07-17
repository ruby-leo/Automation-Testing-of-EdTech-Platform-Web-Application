import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from page_registry import PageRegistry
from utilities.read_json import get_config

# Initializes, maximizes, and navigates the Chrome WebDriver before each test, then closes it after the test finishes
@pytest.fixture(scope="function")
def driver(test_data):
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    driver = webdriver.Chrome(chrome_options)
    driver.explicit_wait = test_data["explicit_wait"]
    driver.set_window_size(1920, 1080)
    driver.get(test_data["base_url"])
    yield driver
    driver.quit()

# Loads the global configuration details from the JSON file once per test execution session
@pytest.fixture(scope="session")
def test_data():
    return get_config()

# Returns the PageRegistry which initializes the corresponding page on demand (uses lazy initialization for optimization)
@pytest.fixture(scope="function")
def pages(driver):
    return PageRegistry(driver)

# Automatically takes a browser screenshot, and attaches it to the Allure report.
@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item):
    report = yield
    #currently configured to take screenshot for each test run
    #modify the below if statement to 'if report.when == "call" and report.failed' to capture screenshot only for failed test
    if report.when == "call":
        driver = item.funcargs.get("driver")
        if driver is None and hasattr(item, "_request"):
            driver = item._request.getfixturevalue("driver")
        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="Screenshot",
                attachment_type = allure.attachment_type.PNG
            )
    return report