Feature: Quote Revision Request
  As a customer
  I want to revise my insurance quote
  So that I can update my coverage criteria

  @smoke @quote_revision
  Scenario: Customer submits a quote revision request
    Given I login to the customer portal with valid credentials
    When I navigate to the customer dashboard
    And I locate and click on the quote revision section
    And I wait for the page to load completely
    Then I verify the current quote details are displayed including coverage amounts, deductibles, policy terms, and personal information
    When I modify at least one criteria field with valid data
    And I click the 'Submit Revision Request' button
    Then I verify the system processes the request and displays loading indicator
