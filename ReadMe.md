# EdTech Web Application Test Automation Framework

A robust automation framework built in Python using Selenium WebDriver, pytest, and pytest-bdd. It validates critical UI behaviors, navigation flow, and authentication logic for the web application.

## 🚀 Framework Architecture & Design Patterns

* **Behavior-Driven Development (BDD):** Tests are described in plain-text Gherkin syntax (.feature files), allowing collaborative communication between technical and non-technical stakeholders.
* **Page Object Model (POM):** Located in the `/pages` directory, isolating UI locators and actions from the actual step verification code.
* **Page Registry Wrapper:** A central registry class (`page_registry.py`) dynamically and lazily initializes page objects on demand to keep tests optimized.

---

## 📂 Project Structure

```text
p1-edtech-web-automation/
├── .venv/                      # Python virtual environment
├── allure-report/              # Generated static dashboard HTML reports
├── allure-results/             # Temporary test execution result data
├── config/
│   └── config.json             # Global environment configurations (URLs, timeouts, etc.)
├── features/                   # Gherkin scenario definition files
│   ├── authentication.feature
│   └── navigation_and_ui.feature
├── pages/                      # Page Object Classes
│   ├── base_page.py
│   ├── home_page.py
│   └── login_page.py
├── step_defs/                  # pytest-bdd step definitions mapping to feature files
│   ├── test_authentication_steps.py
│   └── test_navigation_and_ui_steps.py
├── utilities/
│   └── read_json.py            # Utility helper to load JSON configuration data
├── conftest.py                 # Core hooks, global driver initialization, and screenshot capture
├── page_registry.py            # Registry handling lazy-loading of POM classes
├── pytest.ini                  # Pytest runner configurations
└── requirements.txt            # Python dependencies (Selenium, Pytest-BDD, etc.)
```

---

## 🛠️ Tooling & Dependencies

The core tech stack includes:

* **Python**
* **Selenium** (v4.44.0) - Simulates user interactions with web browsers.
* **pytest** (v9.0.3) - Core test runner framework.
* **pytest-bdd** (v8.1.0) - Integrates Gherkin feature files directly with pytest.
* **pytest-xdist** (v3.8.0) - Enables distributed parallel test execution.
* **allure-pytest-bdd** (v2.16.0) - Bridges BDD executions to Allure reporting.

---

## 🧩 OOP Principles Applied in the Framework
This framework relies heavily on core Object-Oriented Programming (OOP) principles to ensure maintainability, reusability, and clean code separation:

* **Inheritance**: The BasePage parent class provides common operational capabilities (driver setups and explicit waits). Specific pages like HomePage and LoginPage inherit from it to instantly reuse behaviors without code duplication.

* **Encapsulation**: Web element locators and UI interaction logic are securely bundled inside their respective Page Object classes. The PageRegistry restricts direct access using private properties to protect the initialization state.

* **Abstraction**: High-level operational tasks are exposed through intuitive page methods (like is_login_btn_displayed()), hiding the underlying low-level Selenium WebDriver commands (click, send_keys, wait).

---

## 📥 Prerequisites & Setup

1. **Clone the repository:**
```bash
git clone <repository-url>
cd p1-edtech-web-automation
```

2. **Create and activate a virtual environment:**
```bash
# On macOS/Linux:
python3 -m venv .venv
source .venv/bin/activate

# On Windows:
.venv\Scripts\activate
```
3. **Install the dependencies:**
```bash
pip install -r requirements.txt
```
---

## 🔧 Adapting This Framework for Your Project

To repurpose this boilerplate setup for a different application, follow these steps:

1. **Update the Configuration**

Open config/config.json and change the base_url to target your new application, and adjust timeouts if necessary:

```JSON
{
  "base_url": "[https://your-new-application.com](https://your-new-application.com)",
  "explicit_wait": 10
}
```
2. **Create Your Feature Files**

Add a new Gherkin .feature file inside the features/ directory describing your business scenarios.

```Gherkin
Feature: User Profile Dashboard

  Scenario: Verify dashboard profile name
    Given the user is logged into the application
    Then the profile name should match the registered user
```
3. **Build Page Objects (POM)**

Create a new page class inside the pages/ directory inheriting from BasePage to hold your web element locators and action methods:

```Python
from pages.base_page import BasePage

class DashboardPage(BasePage):
    # Action methods using elements inherited from BasePage
    def is_profile_name_displayed(self):
        # Implementation utilizing self.driver or custom find methods
        pass
```
Note: Remember to declare your new page inside page_registry.py so it can be lazily initialized across your tests.

4. **Write Your Step Definitions**

Link your features to your page objects by creating a step definition file inside step_defs/:

```Python
from pytest_bdd import scenarios, given, then

scenarios("../features/dashboard.feature")
@given("the user is logged into the application")
def login_user(pages):
    # Call your login steps here
    pass
@then("the profile name should match the registered user")
def verify_profile_name(pages):
    assert pages.dashboard_page.get_profile_name() == "Expected Name"
```
---

## 🏃 Running Tests

Tests run automatically in headless Chrome using the configurations specified in `conftest.py`. Because we use `pytest-xdist`, tests run in parallel by default to speed up validation.

To run all tests:

```bash
pytest
```

To run a specific test suite file:

```bash
pytest step_defs/test_navigation_and_ui_steps.py
```

### 📸 Automatic Screenshots

The framework is configured to take a screenshot of the browser automatically for every test execution step and attach it directly to the Allure report. You can modify this hook in `conftest.py` if you prefer to only capture screenshots on failures.

---

## 📊 Generating Reports

We use **Allure** to generate rich HTML reports. Test results are automatically cleaned and populated into `allure-results` with every execution.

1. **Generate and open report locally:**
```bash
allure serve allure-results
```

2. **Build a static deployment bundle:**
```bash
allure generate allure-results --clean -o allure-report
```

### 🌐 View Live Results Online
You can view the latest automated test execution results directly in the browser:
👉 **[Click Here to View Live Allure Report](https://ruby-leo.github.io/Automation-Testing-of-EdTech-Platform-Web-Application/)**
