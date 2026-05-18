Feature: Quote Accept and Reject
  As a customer
  I want to review and take action on quotes
  So that I can accept or reject insurance quotes

  Background:
    Given I am logged into the customer portal with valid credentials

  Scenario: Verify Accept and Reject buttons are present on quote review page
    When I navigate to the quotes section from the customer dashboard
    And I select an active quote with status "Pending"
    And I am on the quote details page
    Then I should see the quote details displaying coverage amounts, premium, and terms
    And I should see the "Accept" button
    And I should see the "Reject" button
    And both "Accept" and "Reject" buttons should be clearly labeled and visible
    And both "Accept" and "Reject" buttons should be enabled and clickable

  Scenario: Submit quote revision request with modified criteria
    When I navigate to the quotes section from the customer dashboard
    And I locate and click on the quote revision section
    And I wait for the page to load completely
    Then I should see the current quote details including coverage amounts, deductibles, policy terms, and personal information
    When I modify the coverage amount field with valid data "500000"
    And I click the "Submit Revision Request" button
    Then the system should process the request and display loading indicator
    And I should see the revision request submitted successfully

  Scenario: Validate coverage amount field with real-time feedback
    When I navigate to the quotes section from the customer dashboard
    And I locate and click on the quote revision section
    And I wait for the page to load completely
    Then I should see the coverage amount field
    When I clear the existing coverage amount value
    And I enter a valid coverage amount "250000"
    And I move focus away from the coverage amount field
    Then I should see the real-time validation status display indicating valid input
