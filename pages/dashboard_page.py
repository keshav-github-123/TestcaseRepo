"""Customer Dashboard Page Object"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DashboardPage:
    """Page Object for Customer Dashboard"""

    # Locators
    DASHBOARD_HEADER = (By.CSS_SELECTOR, ".dashboard-header")
    QUOTE_REVISION_LINK = (By.ID, "quoteRevisionLink")
    QUOTE_REVISION_SECTION = (By.CSS_SELECTOR, ".quote-revision-section")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_dashboard_loaded(self):
        """Verify dashboard page is loaded"""
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.DASHBOARD_HEADER)
            )
            return True
        except:
            return False

    def navigate_to_quote_revision(self):
        """Navigate to quote revision section"""
        quote_link = self.wait.until(
            EC.element_to_be_clickable(self.QUOTE_REVISION_LINK)
        )
        quote_link.click()
