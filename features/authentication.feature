Feature: GUVI Platform Authentication
  As a registered or unregistered user
  I want to access login and registration pages and authenticate my account
  So that I can use personal platform features safely

  Background:
    Given the user navigates to the GUVI homepage

  Scenario: Verify visibility and navigation of the Login button (Test-Case-3)
    Then the "Login" button should be visible
    When the user clicks the "Login" button
    Then they should be navigated to the GUVI login page
  Scenario: Verify visibility and navigation of the Sign-Up button (Test-Case-4 & 5)
    Then the "Sign-Up" button should be visible
    When the user clicks the "Sign-Up" button
    Then the redirected URL should load properly and match "https://www.guvi.in/register/"
  Scenario Outline: Verify login functionality with different credential sets (Test-Case-6 & 7)
    Given the user is on the GUVI login page
    When the user enters "<email>" and "<password>"
    And clicks the login button
    Then the user should see the "<expected_outcome>"

    Examples:
      | email             | password       | expected_outcome                                      |
      | valid_user@qa.com | ValidPass123!  | successful redirection to the profile dashboard       |
      | invalid@test.com  | WrongPassword  | failure with an appropriate error message displayed   clear|
      |                   |                | failure with a validation error on empty fields       |

  Scenario: Validate successful user logout (Test-Case-10)
    Given the user is successfully logged into their GUVI profile dashboard
    When the user clicks the "Logout" option
    Then the session should be terminated
    And the user should be redirected to the homepage or login page