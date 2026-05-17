"""Quote Revision Page Object"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class QuoteRevisionPage:
    """Page Object for Quote Revision functionality"""

    # Locators
    PAGE_TITLE = (By.CSS_SELECTOR, ".quote-revision-title")
    COVERAGE_AMOUNT = (By.ID, "coverageAmount")
    DEDUCTIBLE = (By.ID, "deductible")
    POLICY_TERM = (By.ID, "policyTerm")
    PERSONAL_INFO = (By.CSS_SELECTOR, ".personal-information")
    COVERAGE_AMOUNT_INPUT = (By.ID, "coverageAmountInput")
    SUBMIT_BUTTON = (By.ID, "submitRevisionRequest")
    LOADING_INDICATOR = (By.CSS_SELECTOR, ".loading-indicator")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_for_page_load(self):
        """Wait for quote revision page to load completely"""
        self.wait.until(
            EC.visibility_of_element_located(self.PAGE_TITLE)
        )

    def is_coverage_amount_displayed(self):
        """Check if coverage amount is displayed"""
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(self.COVERAGE_AMOUNT)
            )
            return element.is_displayed()
        except:
            return False

    def is_deductible_displayed(self):
        """Check if deductible is displayed"""
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(self.DEDUCTIBLE)
            )
            return element.is_displayed()
        except:
            return False

    def is_policy_term_displayed(self):
        """Check if policy term is displayed"""
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(self.POLICY_TERM)
            )
            return element.is_displayed()
        except:
            return False

    def is_personal_info_displayed(self):
        """Check if personal information is displayed"""
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(self.PERSONAL_INFO)
            )
            return element.is_displayed()
        except:
            return False

    def modify_coverage_amount(self, amount):
        """Modify the coverage amount field"""
        coverage_input = self.wait.until(
            EC.visibility_of_element_located(self.COVERAGE_AMOUNT_INPUT)
        )
        coverage_input.clear()
        coverage_input.send_keys(amount)

    def click_submit_revision_button(self):
        """Click the submit revision request button"""
        submit_btn = self.wait.until(
            EC.element_to_be_clickable(self.SUBMIT_BUTTON)
        )
        submit_btn.click()

    def is_loading_indicator_displayed(self):
        """Check if loading indicator is displayed"""
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(self.LOADING_INDICATOR)
            )
            return element.is_displayed()
        except:
            return False
