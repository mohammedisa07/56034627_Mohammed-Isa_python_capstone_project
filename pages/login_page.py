from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USER_ID = (By.NAME, 'uid')
    PASSWORD = (By.NAME, 'password')
    LOGIN = (By.NAME, 'btnLogin')
    RESET = (By.NAME, 'btnReset')

    def enter_credentials(self, user_id, password):
        self.type_text(self.USER_ID, user_id)
        self.type_text(self.PASSWORD, password)

    def credentials_match(self, user_id, password):
        return (self.visible(self.USER_ID).get_property('value') == user_id
                and self.visible(self.PASSWORD).get_property('value') == password)

    def submit(self):
        self.click(self.LOGIN)
