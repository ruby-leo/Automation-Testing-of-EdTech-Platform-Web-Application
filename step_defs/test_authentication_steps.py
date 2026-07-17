from pytest_bdd import scenarios, given, when, then, parsers
from selenium.webdriver.common.by import By

# Link steps to the Authentication Feature File
scenarios("../features/authentication.feature")

# ========================
# BACKGROUND: Shared Setup
# ========================

@given("the user navigates to the GUVI homepage")
def navigate_to_home(pages):
    """The driver fixture handles browser initialization and opening the home page automatically."""
    pass

# ===============================================================================
# 1. SCENARIO: Verify visibility and navigation of the Login button (Test-Case-3)
# ===============================================================================

@then(parsers.parse('the "{button_name}" button should be visible'))
def check_button_visibility(pages, button_name):
    if button_name == "Login":
        assert pages.home_page.is_login_btn_displayed(), "Login button is not visible."
    elif button_name == "Sign-Up":
        assert pages.home_page.is_sign_up_btn_displayed(), "Sign-Up button is not visible."

@when(parsers.parse('the user clicks the "{button_name}" button'))
def click_specified_button(pages, button_name):
    if button_name == "Login":
        pages.home_page.click(pages.home_page.login_btn)
    elif button_name == "Sign-Up":
        pages.home_page.click(pages.home_page.sign_up_btn)

@then("they should be navigated to the GUVI login page")
def verify_navigation_to_login_page(pages):
    assert pages.login_page.does_url_contain(
        "/sign-in"), f"URL did not contain login path. Current URL: {pages.home_page.get_current_url}"

# =====================================================================================
# 2. SCENARIO: Verify visibility and navigation of the Sign-Up button (Test-Case-4 & 5)
# =====================================================================================

@then(parsers.parse('the redirected URL should load properly and match "{expected_url}"'))
def verify_redirect_url(pages, expected_url):
    assert pages.login_page.does_url_contain(expected_url), f"Failed to redirect. Current URL: {pages.login_page.get_current_url}"

# ============================================================================================
# 3. SCENARIO OUTLINE: Verify login functionality with different credentials (Test-Case-6 & 7)
# ============================================================================================

@given("the user is on the GUVI login page")
def navigate_directly_to_login_page(pages, test_data):
    pages.home_page.navigate_to(test_data["base_url"], "/sign-in")

# Custom regex matching zero or more characters inside quotes ([^"]*)
@when(parsers.re(r'the user enters "(?P<email>[^"]*)" and "(?P<password>[^"]*)"'))
def enter_user_credentials(pages, email, password, test_data):
    #remove whitespaces
    email = email.strip()
    password = password.strip()
    #replace valid email credentials with the test account setup in the config.json file
    resolved_email = test_data["test_account_email"] if email == "valid_user@qa.com" else email
    resolved_password = test_data["test_account_password"] if password == "ValidPass123!" else password
    #enter credentials
    pages.login_page.enter_email(resolved_email)
    pages.login_page.enter_password(resolved_password)

@when("clicks the login button")
def click_login_button(pages):
    pages.login_page.click_sign_in()

@then(parsers.parse('the user should see the "{expected_outcome}"'))
def assert_expected_login_outcome(pages, expected_outcome):
    if expected_outcome == "successful redirection to the profile dashboard":
        assert  pages.home_page.is_gravatar_logo_displayed(), f"Failed to navigate to dashboard. Current URL: {pages.home_page.get_current_url}"

    elif expected_outcome == "failure with an appropriate error message displayed":
        assert pages.login_page.is_login_error_displayed(), "Error message alert block is not displayed."

    elif expected_outcome == "failure with a validation error on empty fields":
        assert pages.login_page.is_validation_error_for_blank_credentials_displayed ,"Empty validation field requirements were bypassed."

# ===========================================================
# 4. SCENARIO: Validate successful user logout (Test-Case-10)
# ===========================================================

@given("the user is successfully logged into their GUVI profile dashboard")
def login_successfully_setup(pages, test_data):
    pages.home_page.navigate_to(test_data["base_url"], "/sign-in")
    pages.login_page.perform_login(test_data["test_account_email"], test_data["test_account_password"])

@when('the user clicks the "Logout" option')
def perform_logout(pages):
    pages.home_page.perform_logout()

@then("the session should be terminated")
def verify_session_terminated(pages):
    assert pages.home_page.is_gravatar_logo_not_displayed(), "Session is still active. Gravatar is visible."

@then("the user should be redirected to the homepage or login page")
def verify_post_logout_redirection(pages):
    current_url = pages.home_page.get_current_url()
    assert  current_url == "https://www.guvi.in/courses/", f"Not redirected to home page. Current URL is: {current_url}"
    assert pages.home_page.is_login_btn_displayed(), f"Not redirected to home page. Login Button is not visible"
    assert pages.home_page.is_sign_up_btn_displayed, f"Not redirected to home page. Sign Up Button is not visible"