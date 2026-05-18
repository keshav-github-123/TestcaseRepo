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


@when('I locate and click on the quote revision section')
def step_click_quote_revision_section(context):
    """Locate and click on quote revision section"""
    context.quote_page = QuotePage(context.driver)
    context.quote_page.click_quote_revision_section()


@when('I wait for the page to load completely')
def step_wait_for_page_load(context):
    """Wait for page to load completely"""
    context.quote_page.wait_for_page_to_load()


@then('I should see the current quote details including coverage amounts, deductibles, policy terms, and personal information')
def step_verify_complete_quote_details(context):
    """Verify all quote details including extended fields are displayed"""
    assert context.quote_page.is_coverage_amount_visible(), "Coverage amount not visible"
    assert context.quote_page.is_deductibles_visible(), "Deductibles not visible"
    assert context.quote_page.is_policy_terms_visible(), "Policy terms not visible"
    assert context.quote_page.is_personal_info_visible(), "Personal information not visible"


@when('I modify the coverage amount field with valid data "{amount}"')
def step_modify_coverage_amount(context, amount):
    """Modify coverage amount field with new value"""
    context.quote_page.modify_coverage_amount(amount)


@when('I click the "{button_name}" button')
def step_click_button(context, button_name):
    """Click specified button"""
    if "Submit Revision Request" in button_name:
        context.quote_page.click_submit_revision_button()


@then('the system should process the request and display loading indicator')
def step_verify_loading_indicator(context):
    """Verify system displays loading indicator"""
    assert context.quote_page.is_loading_indicator_visible(), "Loading indicator not displayed"


@then('I should see the revision request submitted successfully')
def step_verify_revision_success(context):
    """Verify revision request was submitted successfully"""
    assert context.quote_page.is_revision_request_successful(), "Revision request success message not displayed"


@then('I should see the coverage amount field')
def step_verify_coverage_amount_field(context):
    """Verify coverage amount field is visible"""
    assert context.quote_page.is_coverage_amount_field_visible(), "Coverage amount field not visible"


@when('I clear the existing coverage amount value')
def step_clear_coverage_amount(context):
    """Clear coverage amount field"""
    context.quote_page.clear_coverage_amount_field()


@when('I enter a valid coverage amount "{amount}"')
def step_enter_coverage_amount(context, amount):
    """Enter coverage amount value"""
    context.quote_page.enter_coverage_amount(amount)


@when('I move focus away from the coverage amount field')
def step_trigger_blur_coverage_amount(context):
    """Move focus away from coverage amount field to trigger validation"""
    context.quote_page.trigger_blur_on_coverage_amount()


@then('I should see the real-time validation status display indicating valid input')
def step_verify_validation_status(context):
    """Verify real-time validation status is displayed"""
    assert context.quote_page.is_validation_status_displayed() or context.quote_page.is_validation_success_displayed(), \
        "Validation status not displayed"
