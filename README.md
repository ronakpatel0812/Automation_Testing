# Automated Testing Framework - Overview & Guide

Welcome to the automated testing suite! This framework is designed to automatically test user registration and login functionality on the Demo Web Shop application. It runs tests, records videos, captures screenshots on failures, and compiles results into an interactive visual report.

This guide explains the project structure, how the files fit together, and how to run the tests and view reports in non-technical terms.

---

## 🌟 The Big Picture (How It Works)

Imagine hiring a robot assistant to open a browser, click buttons, type text, and make sure your website works as expected. This framework is that robot!

It uses three main tools:
1. **Playwright**: The engine that controls the browser (like opening Chrome, clicking "Login", and filling forms).
2. **Pytest**: The conductor that runs the tests one by one, checks if they passed or failed, and collects stdout (print statements).
3. **Allure**: The decorator that takes the results, screenshots, and videos, and transforms them into a beautiful, interactive web report.

We use the **Page Object Model (POM)** design pattern. This means we separate the **what** (the test steps) from the **how** (how the website is structured). If a button's location changes on the website, we only need to update it in one place (the Page file) instead of updating every single test file.

---

## 📁 Project Structure & File Guide

Here is a directory map of the project, explaining the purpose of each folder and file:

### 1. Test Execution & Setup
*   **[conftest.py](file:///Users/ronakpatel/Desktop/Interview/conftest.py)**: The "brain" of the testing setup. It contains behind-the-scenes instructions (called "fixtures") that launch the browser, open a new page before each test, take screenshots/videos if a test fails, capture print statements, and automatically attach them to the final report.
*   **[pytest.ini](file:///Users/ronakpatel/Desktop/Interview/pytest.ini)**: The settings file for the test runner. It tells the framework where to look for tests and specifies configuration options (such as generating Allure results automatically).
*   **[requirements.txt](file:///Users/ronakpatel/Desktop/Interview/requirements.txt)**: A shopping list of Python packages needed for this framework to run (Playwright, Pytest, Allure-Pytest, and Tomli).

### 2. Pages (The "How")
*   **[Pages/](file:///Users/ronakpatel/Desktop/Interview/Pages)**: This folder holds the website maps.
    *   **[Pages/authentication.py](file:///Users/ronakpatel/Desktop/Interview/Pages/authentication.py)**: Defines where the input fields (username, password) and buttons (login, register) are located on the screen, and the actions (like "type username", "click register") used to interact with them.

### 3. Tests (The "What")
*   **[Tests/](file:///Users/ronakpatel/Desktop/Interview/Tests)**: This folder holds the actual test scenarios.
    *   **[Tests/test_authentication.py](file:///Users/ronakpatel/Desktop/Interview/Tests/test_authentication.py)**: Contains the test scripts (e.g., verifying user registration, logging in a registered user, checking for validation errors on empty forms, and testing invalid inputs).

### 4. Data & Configuration
*   **[config.toml](file:///Users/ronakpatel/Desktop/Interview/config.toml)**: A simple configuration file containing the target website URL (`https://demowebshop.tricentis.com/`) and database configurations.
*   **[Testdata.py](file:///Users/ronakpatel/Desktop/Interview/Testdata.py)**: Generates random, dynamic user information (names, emails, passwords) for registration tests so we don't reuse the same account details.
*   **[registered_users.json](file:///Users/ronakpatel/Desktop/Interview/registered_users.json)**: A local storage file that saves a list of successfully registered users from previous test runs.

### 5. Reports & Outputs
*   **[scripts/generate_allure_report.sh](file:///Users/ronakpatel/Desktop/Interview/scripts/generate_allure_report.sh)**: A terminal script that takes the raw test results and converts them into a single-file interactive Allure HTML report.
*   **`allure-results/`**: A temporary folder where raw data (JSON files, attachments) from the latest test run is stored.
*   **`allure-report/`**: Contains the final compiled report (`index.html`) which can be opened in any web browser.
*   **`artifacts/`**: A local folder that keeps screenshots (`.png`) and videos (`.webm`) of failed test runs for quick reference.

---

## 🚀 How to Run the Tests & View Reports

If you want to run the tests and generate a report, follow these simple steps in your terminal:

### Step 1: Run the tests
Execute the following command to run all test scenarios. It will run in the background, record page videos, and capture logs:
```bash
.venv/bin/pytest
```

### Step 2: Generate the report
Once the tests finish, compile the raw results into a readable report:
```bash
bash scripts/generate_allure_report.sh
```

### Step 3: Open the report
Go to the `allure-report/` directory and open **`index.html`** in any web browser (Safari, Chrome, Firefox, Edge). 

*   You will see an interactive dashboard showing pass/fail statistics.
*   Clicking on any test case will show the steps it executed.
*   **If a test case failed**, you can click on it to see the **error messages**, view the **screenshot** captured at the moment of failure, watch the **video recording** of the browser screen, and read any debug **print statements**!
