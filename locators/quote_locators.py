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
    QUOTE_REVISION_SECTION = "//div[contains(@class, 'quote-revision') or @id='quote-revision-section'] | //a[contains(text(), 'Revise Quote') or contains(text(), 'Quote Revision')]"
    PAGE_LOADER = "//div[contains(@class, 'loader') or contains(@class, 'spinner')] | //div[@id='page-loader']"

    # Revision Details locators
    DEDUCTIBLE_FIELD = "//div[contains(@class, 'deductible')] | //span[contains(@class, 'deductible-amount')]"
    POLICY_TERMS_SECTION = "//div[contains(@class, 'policy-terms')] | //section[@id='policy-terms']"
    PERSONAL_INFO_SECTION = "//div[contains(@class, 'personal-info')] | //section[@id='personal-information']"

    # Revision Form locators
    COVERAGE_AMOUNT_INPUT = "//input[@id='coverage-amount'] | //input[contains(@name, 'coverage')]"
    DEDUCTIBLE_INPUT = "//input[@id='deductible'] | //select[contains(@name, 'deductible')]"
    SUBMIT_REVISION_BUTTON = "//button[contains(text(), 'Submit Revision') or @id='submit-revision-btn']"
    LOADING_INDICATOR = "//div[contains(@class, 'loading') or contains(@class, 'processing')] | //span[contains(text(), 'Processing')]"
