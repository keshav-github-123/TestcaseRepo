"""
Base Page class with common page operations
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from locators.quote_revision_locators import QuoteRevisionLocators


class BasePage:
    """Base page class with common methods for all pages"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.actions = ActionChains(driver)

    def find_element(self, locator):
        """Find element with explicit wait"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        """Find multiple elements"""
        return self.driver.find_elements(*locator)

    def click(self, locator):
        """Click on element"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def enter_text(self, locator, text):
        """Enter text in element"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def clear_field(self, locator):
        """Clear text field"""
        element = self.find_element(locator)
        element.clear()

    def is_element_visible(self, locator):
        """Check if element is visible"""
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.is_displayed()
        except:
            return False

    def get_text(self, locator):
        """Get text from element"""
        element = self.find_element(locator)
        return element.text

    def trigger_blur(self, locator):
        """Trigger blur event by clicking elsewhere"""
        element = self.find_element(locator)
        self.actions.move_to_element(element).perform()
        # Click on body or another element to trigger blur
        self.driver.execute_script("arguments[0].blur();", element)
