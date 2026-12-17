# Guru99 Bank — SDET Bronze Capstone (Python)

Python adaptation of the Java-oriented capstone: Selenium, Pytest, Page Object Model, OpenPyXL and external configuration. All five specified tests are independent and use a fresh browser. TC04 and TC05 reuse the login fixture.

## Setup (Windows)
1. Install Python 3.10+ and Chrome or Edge. Open this folder in VS Code.
2. In a terminal run `py -m venv .venv` then `.venv\Scripts\python.exe -m pip install -r requirements.txt`.
3. Visit https://demo.guru99.com/V4/ and follow Steps To Generate Access. Submit your email manually and copy the generated credentials.
4. Open testdata/TestData.xlsx and fill A2 (User ID) and B2 (Password). Save and close it. Never commit real credentials.
5. Run `.venv\Scripts\python.exe -m pytest` from the project root.
6. Open reports/report.html after execution.

For Edge: `.venv\Scripts\python.exe -m pytest --browser=edge --html=reports/edge.html`.
For Chrome: `.venv\Scripts\python.exe -m pytest --browser=chrome --html=reports/chrome.html`.
For only the first two tests: `.venv\Scripts\python.exe -m pytest -k "tc_01 or tc_02"`.

Selenium Manager handles driver resolution; internet access may be required. The default browser, URL, expected titles and timeout are in config.properties. If the live site changes, inspect its DOM and update the page object locators. No live execution or valid credentials are supplied with this project.
