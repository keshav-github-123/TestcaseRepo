"""
Quote Page object with quote management functionality
"""
from pages.base_page import BasePage
from locators.quote_locators import QuoteLocators


class QuotePage(BasePage):
    """Quote page interactions"""

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = QuoteLocators()

    def navigate_to_quotes_section(self):
        """Navigate to quotes section from dashboard"""
        self.click_element(self.locators.QUOTES_SECTION_LINK)

    def select_active_quote(self, status="Pending"):
        """Select an active quote with specified status"""
        quote_locator = self.locators.ACTIVE_QUOTE_PENDING
        self.click_element(quote_locator)

    def is_coverage_amount_visible(self):
        """Check if coverage amount is displayed"""
        return self.is_element_visible(self.locators.COVERAGE_AMOUNT)

    def is_premium_amount_visible(self):
        """Check if premium amount is displayed"""
        return self.is_element_visible(self.locators.PREMIUM_AMOUNT)

    def is_quote_terms_visible(self):
        """Check if quote terms are displayed"""
        return self.is_element_visible(self.locators.QUOTE_TERMS)

    def is_quote_details_displayed(self):
        """Verify all quote details are displayed"""
        return (self.is_coverage_amount_visible() and
                self.is_premium_amount_visible() and
                self.is_quote_terms_visible())

    def is_accept_button_visible(self):
        """Check if Accept button is visible"""
        return self.is_element_visible(self.locators.ACCEPT_BUTTON)

    def is_reject_button_visible(self):
        """Check if Reject button is visible"""
        return self.is_element_visible(self.locators.REJECT_BUTTON)

    def is_accept_button_enabled(self):
        """Check if Accept button is enabled"""
        return self.is_element_enabled(self.locators.ACCEPT_BUTTON)

    def is_reject_button_enabled(self):
        """Check if Reject button is enabled"""
        return self.is_element_enabled(self.locators.REJECT_BUTTON)

    def get_accept_button_text(self):
        """Get Accept button text"""
        return self.get_element_text(self.locators.ACCEPT_BUTTON)

    def get_reject_button_text(self):
        """Get Reject button text"""
        return self.get_element_text(self.locators.REJECT_BUTTON)

    def are_buttons_clearly_labeled(self):
        """Verify buttons are clearly labeled"""
        accept_text = self.get_accept_button_text()
        reject_text = self.get_reject_button_text()
        return "Accept" in accept_text and "Reject" in reject_text

    def navigate_to_quote_revision_page(self):
        """Navigate to quote revision page"""
        self.navigate_to_quotes_section()
        self.select_active_quote("Active")
        self.click_element(self.locators.QUOTE_REVISION_LINK)

    def is_coverage_amount_field_visible(self):
        """Check if coverage amount field is visible"""
        return self.is_element_visible(self.locators.COVERAGE_AMOUNT_FIELD)

    def clear_coverage_amount_field(self):
        """Clear coverage amount field"""
        element = self.find_element(self.locators.COVERAGE_AMOUNT_FIELD)
        element.clear()

    def enter_coverage_amount(self, amount):
        """Enter coverage amount value"""
        self.enter_text(self.locators.COVERAGE_AMOUNT_FIELD, amount)

    def trigger_field_blur(self):
        """Trigger blur event on coverage field to activate validation"""
        self.driver.execute_script(
            f"document.evaluate(\"{self.locators.COVERAGE_AMOUNT_FIELD}\", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue.blur();"
        )

    def is_validation_message_displayed(self):
        """Check if validation message is displayed"""
        return self.is_element_visible(self.locators.VALIDATION_MESSAGE, timeout=5)

    def is_validation_successful(self):
        """Check if validation shows success status"""
        try:
            return self.is_element_visible(self.locators.VALIDATION_SUCCESS, timeout=5)
        except:
            return not self.is_element_visible(self.locators.VALIDATION_ERROR, timeout=2)
