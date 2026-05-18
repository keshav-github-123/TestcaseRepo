"""
Step definitions for Quote Management feature
"""
from behave import given, when, then
from pages.login_page import LoginPage
from pages.quote_page import QuotePage


@given('I am logged into the customer portal with valid credentials')
def step_login_to_portal(context):
    """Login to customer portal"""
    context.login_page = LoginPage(context.driver)
    username = context.config.userdata.get("username", "test_user@example.com")
    password = context.config.userdata.get("password", "Test@1234")
    context.login_page.login(username, password)
    assert context.login_page.is_logged_in(), "Login failed"


@when('I navigate to the quotes section from the customer dashboard')
def step_navigate_to_quotes(context):
    """Navigate to quotes section"""
    context.quote_page = QuotePage(context.driver)
    context.quote_page.navigate_to_quotes_section()


@when('I select an active quote with status "{status}"')
def step_select_active_quote(context, status):
    """Select active quote"""
    context.quote_page.select_active_quote(status)


@when('I am on the quote details page')
def step_on_quote_details_page(context):
    """Verify on quote details page"""
    assert context.quote_page.is_quote_details_displayed(), "Not on quote details page"


@then('I should see the quote details displaying coverage amounts, premium, and terms')
def step_verify_quote_details(context):
    """Verify quote details are displayed"""
    assert context.quote_page.is_coverage_amount_visible(), "Coverage amount not visible"
    assert context.quote_page.is_premium_amount_visible(), "Premium amount not visible"
    assert context.quote_page.is_quote_terms_visible(), "Quote terms not visible"


@then('I should see the "{button_name}" button')
def step_verify_button_visible(context, button_name):
    """Verify button is visible"""
    if button_name == "Accept":
        assert context.quote_page.is_accept_button_visible(), f"{button_name} button not visible"
    elif button_name == "Reject":
        assert context.quote_page.is_reject_button_visible(), f"{button_name} button not visible"


@then('both "{button1}" and "{button2}" buttons should be clearly labeled and visible')
def step_verify_buttons_labeled_and_visible(context, button1, button2):
    """Verify both buttons are clearly labeled and visible"""
    assert context.quote_page.is_accept_button_visible(), "Accept button not visible"
    assert context.quote_page.is_reject_button_visible(), "Reject button not visible"
    assert context.quote_page.are_buttons_clearly_labeled(), "Buttons not clearly labeled"


@then('both "{button1}" and "{button2}" buttons should be enabled and clickable')
def step_verify_buttons_enabled(context, button1, button2):
    """Verify both buttons are enabled"""
    assert context.quote_page.is_accept_button_enabled(), "Accept button not enabled"
    assert context.quote_page.is_reject_button_enabled(), "Reject button not enabled"


@when('I navigate to the customer dashboard')
def step_navigate_to_dashboard(context):
    """Navigate to customer dashboard"""
    context.quote_page = QuotePage(context.driver)
    assert context.login_page.is_logged_in(), "User not logged in"


@when('I locate and click on the quote revision section')
def step_click_quote_revision_section(context):
    """Locate and click on quote revision section"""
    context.quote_page.click_quote_revision_section()


@when('I wait for the page to load completely')
def step_wait_for_page_load(context):
    """Wait for page to load completely"""
    assert context.quote_page.wait_for_revision_page_load(), "Revision page did not load"


@then('I should verify the current quote details are displayed including coverage amounts, deductibles, policy terms, and personal information')
def step_verify_quote_revision_details(context):
    """Verify all quote revision details are displayed"""
    assert context.quote_page.is_coverage_amount_visible(), "Coverage amount not visible"
    assert context.quote_page.is_deductible_visible(), "Deductible not visible"
    assert context.quote_page.is_quote_terms_visible(), "Policy terms not visible"
    assert context.quote_page.is_personal_information_visible(), "Personal information not visible"


@when('I modify at least one criteria field with valid data')
def step_modify_criteria_field(context):
    """Modify at least one criteria field"""
    context.quote_page.modify_coverage_amount("500000")


@when('I click the \'Submit Revision Request\' button')
def step_click_submit_revision(context):
    """Click Submit Revision Request button"""
    context.quote_page.click_submit_revision_button()


@then('I should verify the system processes the request and displays loading indicator')
def step_verify_loading_indicator(context):
    """Verify system shows loading indicator"""
    assert context.quote_page.is_loading_indicator_visible(), "Loading indicator not displayed"
