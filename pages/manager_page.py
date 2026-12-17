from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ManagerPage(BasePage):
    MANAGER = (By.LINK_TEXT, 'Manager')
    NEW_CUSTOMER = (By.LINK_TEXT, 'New Customer')

    def wait_until_loaded(self):
        self.visible(self.MANAGER)
        self.visible(self.NEW_CUSTOMER)
