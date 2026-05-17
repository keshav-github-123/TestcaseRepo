"""Step definitions for Quote Revision feature"""
from behave import given, when, then
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.quote_revision_page import QuoteRevisionPage
from utils.config import Config


@given('I login to the customer portal with valid credentials')
def step_login_with_valid_credentials(context):
    """Login to customer portal with valid credentials"""
    context.driver.get(Config.LOGIN_URL)
    login_page = LoginPage(context.driver)
    login_page.login(Config.VALID_USERNAME, Config.VALID_PASSWORD)


@when('I navigate to the customer dashboard')
def step_navigate_to_dashboard(context):
    """Navigate to customer dashboard"""
    context.dashboard_page = DashboardPage(context.driver)
    assert context.dashboard_page.is_dashboard_loaded(), "Dashboard did not load successfully"


@when('I locate and click on the quote revision section')
def step_click_quote_revision_section(context):
    """Locate and click on quote revision section"""
    context.dashboard_page.navigate_to_quote_revision()


@when('I wait for the page to load completely')
def step_wait_for_page_load(context):
    """Wait for page to load completely"""
    context.quote_revision_page = QuoteRevisionPage(context.driver)
    context.quote_revision_page.wait_for_page_load()


@then('I verify the current quote details are displayed including coverage amounts, deductibles, policy terms, and personal information')
def step_verify_quote_details(context):
    """Verify all quote details are displayed"""
    assert context.quote_revision_page.is_coverage_amount_displayed(), \
        "Coverage amount is not displayed"
    assert context.quote_revision_page.is_deductible_displayed(), \
        "Deductible is not displayed"
    assert context.quote_revision_page.is_policy_term_displayed(), \
        "Policy term is not displayed"
    assert context.quote_revision_page.is_personal_info_displayed(), \
        "Personal information is not displayed"


@when('I modify at least one criteria field with valid data')
def step_modify_criteria_field(context):
    """Modify at least one criteria field"""
    context.quote_revision_page.modify_coverage_amount(Config.NEW_COVERAGE_AMOUNT)


@when('I click the \'Submit Revision Request\' button')
def step_click_submit_button(context):
    """Click the submit revision request button"""
    context.quote_revision_page.click_submit_revision_button()


@then('I verify the system processes the request and displays loading indicator')
def step_verify_loading_indicator(context):
    """Verify loading indicator is displayed"""
    assert context.quote_revision_page.is_loading_indicator_displayed(), \
        "Loading indicator is not displayed"
