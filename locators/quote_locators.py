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

    # Quote Revision Section locators
    QUOTE_REVISION_SECTION = "//a[contains(text(), 'Revise Quote') or contains(text(), 'Quote Revision') or @id='quote-revision-link']"
    PAGE_LOADING_INDICATOR = "//div[contains(@class, 'loading') or contains(@class, 'spinner')]"

    # Quote Details - Extended fields
    DEDUCTIBLES_FIELD = "//div[@class='deductibles'] | //span[contains(@class, 'deductible')]"
    POLICY_TERMS_FIELD = "//div[@class='policy-terms'] | //section[contains(@class, 'policy-terms')]"
    PERSONAL_INFO_SECTION = "//div[contains(@class, 'personal-info') or contains(@class, 'customer-details')]"

    # Quote Revision Form locators
    COVERAGE_AMOUNT_INPUT = "//input[@id='coverage-amount' or @name='coverageAmount' or contains(@class, 'coverage-input')]"
    DEDUCTIBLE_INPUT = "//input[@id='deductible' or @name='deductible' or contains(@class, 'deductible-input')]"
    POLICY_TERM_DROPDOWN = "//select[@id='policy-term' or @name='policyTerm']"
    SUBMIT_REVISION_BUTTON = "//button[contains(text(), 'Submit Revision Request') or @id='submit-revision-btn']"

    # Revision Request Success indicators
    LOADING_INDICATOR = "//div[contains(@class, 'loading') or contains(@class, 'processing-indicator') or @id='loading-spinner']"
    SUCCESS_MESSAGE = "//div[contains(@class, 'success-message') or contains(text(), 'successfully submitted')]"
    REVISION_REQUEST_CONFIRMATION = "//div[contains(@class, 'confirmation') or contains(text(), 'revision request')]"

    # Validation feedback locators
    VALIDATION_STATUS_MESSAGE = "//div[contains(@class, 'validation-message') or contains(@class, 'validation-feedback') or @id='validation-status']"
    VALIDATION_SUCCESS_INDICATOR = "//div[contains(@class, 'validation-success') or contains(@class, 'valid-input') or contains(@class, 'success')]"
    VALIDATION_ERROR_INDICATOR = "//div[contains(@class, 'validation-error') or contains(@class, 'error-message') or contains(@class, 'invalid')]"
