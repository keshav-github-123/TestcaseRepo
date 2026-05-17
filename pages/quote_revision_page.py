"""
Quote Revision Page Object
"""
from pages.base_page import BasePage
from locators.quote_revision_locators import QuoteRevisionLocators


class QuoteRevisionPage(BasePage):
    """Page object for Quote Revision page"""

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = QuoteRevisionLocators

    def navigate_to_quote_revision(self):
        """Navigate to quote revision page"""
        # TODO: Replace with actual URL from configuration
        self.driver.get("https://example.com/quote/revision")

    def is_page_loaded(self):
        """Check if quote revision page is loaded"""
        return self.is_element_visible(self.locators.PAGE_TITLE)

    def is_coverage_amount_field_visible(self):
        """Check if coverage amount field is visible"""
        return self.is_element_visible(self.locators.COVERAGE_AMOUNT_FIELD)

    def clear_coverage_amount(self):
        """Clear coverage amount field"""
        self.clear_field(self.locators.COVERAGE_AMOUNT_FIELD)

    def enter_coverage_amount(self, amount):
        """Enter coverage amount"""
        self.enter_text(self.locators.COVERAGE_AMOUNT_FIELD, amount)

    def trigger_field_validation(self):
        """Trigger field validation by moving focus away"""
        self.trigger_blur(self.locators.COVERAGE_AMOUNT_FIELD)

    def get_validation_status(self):
        """Get validation status message"""
        try:
            return self.get_text(self.locators.VALIDATION_MESSAGE)
        except:
            return None

    def is_validation_successful(self):
        """Check if validation is successful"""
        try:
            return self.is_element_visible(self.locators.VALIDATION_SUCCESS_INDICATOR)
        except:
            return False
