"""
Step definitions for Quote Revision feature
"""
from behave import given, when, then
from pages.quote_revision_page import QuoteRevisionPage


@given('I navigate to the quote revision page with an existing active quote')
def step_navigate_to_quote_revision_page(context):
    """Navigate to quote revision page with active quote"""
    context.quote_page = QuoteRevisionPage(context.driver)
    context.quote_page.navigate_to_quote_revision()
    assert context.quote_page.is_page_loaded(), "Quote revision page did not load"


@when('I locate the coverage amount field')
def step_locate_coverage_amount_field(context):
    """Locate the coverage amount field"""
    assert context.quote_page.is_coverage_amount_field_visible(), \
        "Coverage amount field is not visible"


@when('I clear the existing coverage amount value')
def step_clear_coverage_amount(context):
    """Clear existing coverage amount value"""
    context.quote_page.clear_coverage_amount()


@when('I enter a valid coverage amount "{amount}" between $10,000 and $1,000,000')
def step_enter_valid_coverage_amount(context, amount):
    """Enter valid coverage amount"""
    context.quote_page.enter_coverage_amount(amount)


@when('I move focus away from the field to trigger validation')
def step_trigger_validation(context):
    """Move focus away to trigger validation"""
    context.quote_page.trigger_field_validation()


@then('I should observe the real-time validation status display showing success')
def step_verify_validation_status(context):
    """Verify real-time validation status"""
    validation_status = context.quote_page.get_validation_status()
    assert validation_status == "success" or context.quote_page.is_validation_successful(), \
        f"Validation failed. Expected success but got: {validation_status}"
