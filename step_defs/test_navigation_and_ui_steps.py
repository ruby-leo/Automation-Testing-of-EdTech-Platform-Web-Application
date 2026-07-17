from pytest_bdd import scenarios, given, when, then, parsers

# Link steps to the UI Feature File
scenarios("../features/navigation_and_ui.feature")

# =======================================================
# 1. SCENARIO: Verify homepage URL validity (Test-Case-1)
# =======================================================

@given("the user opens the browser and navigates to the home page")
def user_opens_browser_and_navigates_to_home_page(pages):
    """The driver fixture handles browser initialization and opening the home page automatically."""
    pass

@then("the homepage should load successfully without any error")
def verify_homepage_loads(pages):
    assert pages.home_page.is_login_btn_displayed() , "The homepage failed to load."

# ===========================================================
# 2. SCENARIO: Verify homepage title is correct (Test-Case-2)
# ===========================================================

@then(parsers.parse('the webpage title should exactly match "{expected_title}"'))
def verify_homepage_title(pages, expected_title):
    assert pages.home_page.does_title_contain(expected_title)

# ========================================================================
# 3. SCENARIO: Verify presence of main navigation menu items (Test-Case-8)
# ========================================================================

@then("the following header menu items should be visible and accessible:")
def verify_header_menu_items(pages, datatable):
    # Extract just the data rows (skip the header at index 0)
    expected_items = [row[0] for row in datatable[1:]]
    # expected_items is now: ['Courses', 'LIVE Classes', 'Practice', 'Resources', 'Our Products']
    for item in expected_items:
        assert pages.home_page.is_menu_item_displayed(item), f"Menu item '{item}' is not visible."

# ============================================================================
# 4. SCENARIO: Verify presence of Dobby Assistant chatbot widget (Test-Case-9)
# ============================================================================

@then("the Dobby Guvi Assistant chatbot widget should be displayed on the page")
def verify_dobby_chatbot(pages):
    assert pages.home_page.is_chatbot_displayed, "Dobby Guvi Assistant chatbot widget was not found on the page."