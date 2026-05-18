"""
Base Page class with common page interactions
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException


class BasePage:
    """Base page class with common methods for all pages"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator, timeout=10):
        """Find element with explicit wait"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located((By.XPATH, locator)))

    def find_elements(self, locator, timeout=10):
        """Find multiple elements with explicit wait"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located((By.XPATH, locator)))

    def click_element(self, locator):
        """Click on element after waiting for it to be clickable"""
        element = self.wait.until(EC.element_to_be_clickable((By.XPATH, locator)))
        element.click()

    def enter_text(self, locator, text):
        """Enter text into input field"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def is_element_visible(self, locator, timeout=10):
        """Check if element is visible"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located((By.XPATH, locator)))
            return True
        except TimeoutException:
            return False

    def is_element_enabled(self, locator):
        """Check if element is enabled"""
        element = self.find_element(locator)
        return element.is_enabled()

    def get_element_text(self, locator):
        """Get text from element"""
        element = self.find_element(locator)
        return element.text

    def wait_for_element_invisible(self, locator, timeout=10):
        """Wait for element to become invisible"""
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.invisibility_of_element_located((By.XPATH, locator)))
            return True
        except TimeoutException:
            return True
