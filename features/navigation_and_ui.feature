Feature: GUVI Homepage Navigation and UI Elements
  As a visitor to the GUVI platform
  I want to verify that the landing page loads correctly and displays key elements
  So that I can navigate the site easily and access learning resources

  Background:
    Given the user opens the browser and navigates to the home page

  Scenario: Verify homepage URL validity (Test-Case-1)
    Then the homepage should load successfully without any error

  Scenario: Verify homepage title is correct (Test-Case-2)
    Then the webpage title should exactly match "GUVI | Learn to code in your native language"

  Scenario: Verify presence of main navigation menu items (Test-Case-8)
    Then the following header menu items should be visible and accessible:
      | Menu Item    |
      | Courses      |
      | LIVE Classes |
      | Practice     |
      | Resources    |
      | Our Products |
  Scenario: Verify presence of Dobby Assistant chatbot widget (Test-Case-9)
    Then the Dobby Guvi Assistant chatbot widget should be displayed on the page