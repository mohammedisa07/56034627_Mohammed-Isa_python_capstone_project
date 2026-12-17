from utilities.common import CommonUtils


def test_tc_01_login_page_title(login_page, config):
    assert login_page.wait_for_title(config['login_title']) == config['login_title']


def test_tc_02_login_ui_elements(login_page):
    assert login_page.visible(login_page.USER_ID).is_displayed()
    assert login_page.visible(login_page.PASSWORD).is_displayed()
    assert login_page.visible(login_page.LOGIN).get_property('value') == 'LOGIN'
    assert login_page.visible(login_page.RESET).get_property('value') == 'RESET'


def test_tc_03_successful_login(login_page, manager_page, config):
    user_id, password = CommonUtils.read_credentials()
    login_page.enter_credentials(user_id, password)
    assert login_page.credentials_match(user_id, password), 'Credentials were not populated correctly'
    login_page.submit()
    manager_page.wait_until_loaded()
    assert manager_page.wait_for_title(config['manager_title']) == config['manager_title']


def test_tc_04_manager_page_title(logged_in, config):
    assert logged_in.wait_for_title(config['manager_title']) == config['manager_title']


def test_tc_05_manager_ui_elements(logged_in):
    assert logged_in.visible(logged_in.MANAGER).is_displayed()
    assert logged_in.visible(logged_in.NEW_CUSTOMER).is_displayed()
