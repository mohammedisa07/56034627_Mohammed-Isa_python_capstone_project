# Guru99 Bank – SDET Bronze Capstone Project (Python)

## Project Overview

The objective of this capstone project is to develop an automation testing framework for the Guru99 Bank web application using Python, Selenium WebDriver and Pytest.

The framework follows the Page Object Model (POM) design pattern and automates five test scenarios covering login functionality, page title validation and UI element verification.

Login credentials are retrieved from an external Excel file using OpenPyXL, while the application URL, browser type and expected page titles are maintained in a configuration file.

## Test Cases

| Test Case | Description |
|---|---|
| TC01 | Validate the login page title. |
| TC02 | Verify the presence of User ID, Password, LOGIN and RESET elements. |
| TC03 | Read credentials from Excel and validate successful login. |
| TC04 | Validate the Manager homepage title. |
| TC05 | Verify the presence of Manager and New Customer hyperlinks. |

## Tools and Technologies

- Python
- Selenium WebDriver
- Pytest
- OpenPyXL
- Page Object Model (POM)
- Pytest HTML
- PyCharm

## Setup and Configuration

1. Open the project in PyCharm.
2. Configure the Python interpreter.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Generate login credentials from https://demo.guru99.com/V4/.
5. Enter the generated User ID and Password in `testdata/TestData.xlsx`.
6. Configure the browser and application settings in `config.properties`.

## Test Execution

Execute all five test cases:

```bash
python -m pytest -v
```

Execute using Chrome:

```bash
python -m pytest -v --browser=chrome
```

Execute using Microsoft Edge:

```bash
python -m pytest -v --browser=edge
```

## Test Report

Generate an HTML execution report:

```bash
python -m pytest --html=reports/report.html --self-contained-html
```

The generated report contains the test execution status, execution duration and failure details.

## Framework Implementation

All five test cases are independent and use a fresh browser session. TC04 and TC05 reuse the login fixture to avoid code duplication.

Selenium Manager handles browser driver resolution, while Pytest fixtures manage browser initialization and termination.

The framework supports both Chrome and Edge without requiring changes to the test scripts. Actual login credentials are not included in the repository for security reasons.
