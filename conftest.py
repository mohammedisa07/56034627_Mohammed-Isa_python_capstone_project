import pytest
from selenium import webdriver
from utilities.common import CommonUtils
from pages.login_page import LoginPage
from pages.manager_page import ManagerPage


def pytest_addoption(parser):
    parser.addoption('--browser', choices=['chrome', 'edge'], default=None)

@pytest.fixture(scope='session')
def config():
    return CommonUtils.read_config()

@pytest.fixture
def driver(request, config):
    browser = request.config.getoption('--browser') or config['browser'].lower()
    if browser == 'chrome':
        instance = webdriver.Chrome()
    elif browser == 'edge':
        instance = webdriver.Edge()
    else:
        raise ValueError(f'Unsupported browser: {browser}')
    try:
        instance.maximize_window()
        instance.get(config['url'])
        yield instance
    finally:
        instance.quit()

@pytest.fixture
def login_page(driver, config):
    return LoginPage(driver, config.getint('timeout'))

@pytest.fixture
def manager_page(driver, config):
    return ManagerPage(driver, config.getint('timeout'))

@pytest.fixture
def logged_in(login_page, manager_page):
    user_id, password = CommonUtils.read_credentials()
    login_page.enter_credentials(user_id, password)
    login_page.submit()
    manager_page.wait_until_loaded()
    return manager_page
