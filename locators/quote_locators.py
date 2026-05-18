"""
Centralized locators for Quote Management pages
"""

class QuoteLocators:
    """Locators for Quote related pages"""

    # Dashboard locators
    QUOTES_SECTION_LINK = "//a[contains(text(), 'Quotes') or @id='quotes-link']"

    # Quotes List locators
    ACTIVE_QUOTE_PENDING = "//div[contains(@class, 'quote-item')]//span[contains(text(), 'Pending') or contains(text(), 'Active')]/.."
    QUOTE_CARD_SELECTOR = ".quote-card"

    # Quote Details Page locators
    COVERAGE_AMOUNT = "//div[@class='coverage-amount'] | //span[contains(@class, 'coverage')]"
    PREMIUM_AMOUNT = "//div[@class='premium-amount'] | //span[contains(@class, 'premium')]"
    QUOTE_TERMS = "//div[@class='terms'] | //section[contains(@class, 'terms')]"

    # Action buttons
    ACCEPT_BUTTON = "//button[contains(text(), 'Accept') or @id='accept-quote-btn']"
    REJECT_BUTTON = "//button[contains(text(), 'Reject') or @id='reject-quote-btn']"
    ACTION_BUTTONS_SECTION = "//div[contains(@class, 'action-buttons') or contains(@class, 'quote-actions')]"

    # Quote Revision Page locators
    QUOTE_REVISION_LINK = "//a[contains(text(), 'Revise') or @id='revise-quote-btn' or contains(@class, 'revise-quote')]"
    COVERAGE_AMOUNT_FIELD = "//input[@id='coverage-amount' or @name='coverageAmount' or contains(@class, 'coverage-amount-input')]"
    VALIDATION_MESSAGE = "//span[contains(@class, 'validation-message')] | //div[contains(@class, 'validation-status')] | //p[contains(@class, 'field-error') or contains(@class, 'field-success')]"
    VALIDATION_SUCCESS = "//span[contains(@class, 'success')] | //div[contains(@class, 'valid')] | //i[contains(@class, 'check')]"
    VALIDATION_ERROR = "//span[contains(@class, 'error')] | //div[contains(@class, 'invalid')] | //i[contains(@class, 'error')]"
