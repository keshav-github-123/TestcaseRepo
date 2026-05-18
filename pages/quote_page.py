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

    def click_quote_revision_section(self):
        """Click on quote revision section link"""
        self.click_element(self.locators.QUOTE_REVISION_SECTION)

    def wait_for_page_to_load(self):
        """Wait for page loading to complete"""
        self.wait_for_element_to_disappear(self.locators.PAGE_LOADING_INDICATOR)

    def is_deductibles_visible(self):
        """Check if deductibles field is displayed"""
        return self.is_element_visible(self.locators.DEDUCTIBLES_FIELD)

    def is_policy_terms_visible(self):
        """Check if policy terms field is displayed"""
        return self.is_element_visible(self.locators.POLICY_TERMS_FIELD)

    def is_personal_info_visible(self):
        """Check if personal information section is displayed"""
        return self.is_element_visible(self.locators.PERSONAL_INFO_SECTION)

    def is_complete_quote_details_displayed(self):
        """Verify all quote details including extended fields are displayed"""
        return (self.is_coverage_amount_visible() and
                self.is_deductibles_visible() and
                self.is_policy_terms_visible() and
                self.is_personal_info_visible())

    def modify_coverage_amount(self, amount):
        """Modify coverage amount field with new value"""
        self.enter_text(self.locators.COVERAGE_AMOUNT_INPUT, amount)

    def click_submit_revision_button(self):
        """Click Submit Revision Request button"""
        self.click_element(self.locators.SUBMIT_REVISION_BUTTON)

    def is_loading_indicator_visible(self):
        """Check if loading indicator is displayed"""
        return self.is_element_visible(self.locators.LOADING_INDICATOR, timeout=5)

    def is_revision_request_successful(self):
        """Check if revision request was submitted successfully"""
        return (self.is_element_visible(self.locators.SUCCESS_MESSAGE) or
                self.is_element_visible(self.locators.REVISION_REQUEST_CONFIRMATION))

    def is_coverage_amount_field_visible(self):
        """Check if coverage amount input field is visible"""
        return self.is_element_visible(self.locators.COVERAGE_AMOUNT_INPUT)

    def clear_coverage_amount_field(self):
        """Clear the coverage amount input field"""
        element = self.find_element(self.locators.COVERAGE_AMOUNT_INPUT)
        element.clear()

    def enter_coverage_amount(self, amount):
        """Enter coverage amount value into the input field"""
        self.enter_text(self.locators.COVERAGE_AMOUNT_INPUT, amount)

    def trigger_blur_on_coverage_amount(self):
        """Move focus away from coverage amount field to trigger validation"""
        from selenium.webdriver.common.keys import Keys
        element = self.find_element(self.locators.COVERAGE_AMOUNT_INPUT)
        element.send_keys(Keys.TAB)

    def is_validation_status_displayed(self):
        """Check if validation status message is displayed"""
        return self.is_element_visible(self.locators.VALIDATION_STATUS_MESSAGE, timeout=5)

    def is_validation_success_displayed(self):
        """Check if validation success indicator is displayed"""
        return self.is_element_visible(self.locators.VALIDATION_SUCCESS_INDICATOR, timeout=5)

    def get_validation_message(self):
        """Get validation status message text"""
        return self.get_element_text(self.locators.VALIDATION_STATUS_MESSAGE)
