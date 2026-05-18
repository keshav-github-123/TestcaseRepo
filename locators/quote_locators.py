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

    # Quote Revision locators
    QUOTE_REVISION_SECTION = "//a[contains(text(), 'Quote Revision') or contains(text(), 'Revise Quote') or @id='quote-revision-link']"
    REVISION_PAGE_HEADER = "//h1[contains(text(), 'Quote Revision') or contains(text(), 'Revise Quote')] | //div[contains(@class, 'revision-header')]"
    DEDUCTIBLE_AMOUNT = "//div[@class='deductible-amount'] | //span[contains(@class, 'deductible')] | //label[contains(text(), 'Deductible')]/.."
    PERSONAL_INFORMATION_SECTION = "//div[contains(@class, 'personal-info')] | //section[@id='personal-information']"
    COVERAGE_AMOUNT_INPUT = "//input[@id='coverage-amount' or @name='coverage-amount' or contains(@class, 'coverage-input')]"
    SUBMIT_REVISION_BUTTON = "//button[contains(text(), 'Submit Revision') or contains(text(), 'Submit Request') or @id='submit-revision-btn']"
    LOADING_INDICATOR = "//div[contains(@class, 'loading') or contains(@class, 'spinner')] | //span[contains(@class, 'loader')]"
