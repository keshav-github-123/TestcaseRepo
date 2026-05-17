"""
Centralized locators for Login page
"""

class LoginLocators:
    """Locators for Login page"""

    USERNAME_INPUT = "//input[@id='username' or @name='username' or @type='email']"
    PASSWORD_INPUT = "//input[@id='password' or @name='password' or @type='password']"
    LOGIN_BUTTON = "//button[contains(text(), 'Login') or contains(text(), 'Sign In') or @type='submit']"
    DASHBOARD_INDICATOR = "//h1[contains(text(), 'Dashboard')] | //div[contains(@class, 'dashboard')]"
