Feature: Quote Revision Coverage Amount Validation
  As a user revising a quote
  I want to update the coverage amount with real-time validation
  So that I can ensure the coverage amount is within acceptable limits

  Scenario: Validate coverage amount field accepts valid input with real-time validation
    Given I navigate to the quote revision page with an existing active quote
    When I locate the coverage amount field
    And I clear the existing coverage amount value
    And I enter a valid coverage amount "50000" between $10,000 and $1,000,000
    And I move focus away from the field to trigger validation
    Then I should observe the real-time validation status display showing success
