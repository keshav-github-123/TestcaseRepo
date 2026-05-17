"""
Locators for Quote Revision Page
"""
from selenium.webdriver.common.by import By


class QuoteRevisionLocators:
    """Centralized locators for Quote Revision page elements"""

    # Page identification
    PAGE_TITLE = (By.XPATH, "//h1[contains(text(), 'Quote Revision')]")

    # Coverage Amount Field
    COVERAGE_AMOUNT_FIELD = (By.ID, "coverageAmount")
    # Alternative locators (uncomment and use if needed)
    # COVERAGE_AMOUNT_FIELD = (By.NAME, "coverage_amount")
    # COVERAGE_AMOUNT_FIELD = (By.XPATH, "//input[@placeholder='Coverage Amount']")

    # Validation indicators
    VALIDATION_MESSAGE = (By.XPATH, "//div[contains(@class, 'validation-message')]")
    VALIDATION_SUCCESS_INDICATOR = (By.XPATH, "//span[contains(@class, 'validation-success')]")
    VALIDATION_ERROR_INDICATOR = (By.XPATH, "//span[contains(@class, 'validation-error')]")
