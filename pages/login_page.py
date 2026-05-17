"""
Login Page object with login functionality
"""
from pages.base_page import BasePage
from locators.login_locators import LoginLocators


class LoginPage(BasePage):
    """Login page interactions"""

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = LoginLocators()

    def enter_username(self, username):
        """Enter username"""
        self.enter_text(self.locators.USERNAME_INPUT, username)

    def enter_password(self, password):
        """Enter password"""
        self.enter_text(self.locators.PASSWORD_INPUT, password)

    def click_login_button(self):
        """Click login button"""
        self.click_element(self.locators.LOGIN_BUTTON)

    def login(self, username, password):
        """Complete login flow"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def is_logged_in(self):
        """Verify user is logged in by checking dashboard presence"""
        return self.is_element_visible(self.locators.DASHBOARD_INDICATOR)
