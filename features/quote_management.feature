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
