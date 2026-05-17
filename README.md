# Test Automation Framework - Customer Portal

## Framework Structure

This is a **Python Behave BDD** test automation framework for the Customer Portal application.

### Directory Structure

```
repo_7cfc587bea7b4dc3986fcea2ed80ffd7/
├── features/                    # Feature files (BDD scenarios)
│   ├── quote_management.feature
│   ├── environment.py          # Behave hooks (setup/teardown)
│   └── steps/                  # Step definitions
│       └── quote_steps.py
├── pages/                      # Page Object Model
│   ├── base_page.py           # Base page with common methods
│   ├── login_page.py          # Login page interactions
│   └── quote_page.py          # Quote page interactions
├── locators/                   # Centralized locators
│   ├── login_locators.py
│   └── quote_locators.py
├── config/                     # Configuration files
│   └── behave.ini
├── requirements.txt            # Python dependencies
└── CHANGELOG.txt              # Change log for all modifications
```

## Architecture Guidelines

### Feature Files
- Located in `features/` directory
- Written in Gherkin syntax (Given-When-Then)
- Contains test scenarios and descriptions
- No implementation logic

### Step Definitions
- Located in `features/steps/` directory
- Implements the steps from feature files
- Contains assertions and validation logic
- Maps to page object methods

### Page Objects
- Located in `pages/` directory
- Each page has its own class
- Contains UI interaction methods
- Inherits from `BasePage` for common functionality
- No assertions in page objects

### Locators
- Located in `locators/` directory
- Centralized XPath/CSS selectors
- One file per page/module
- Easy to maintain and update

## Setup

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Configure test data in behave userdata:
```bash
behave -D username=your_email@example.com -D password=your_password -D base_url=https://portal-url.com
```

## Running Tests

Run all tests:
```bash
behave
```

Run specific feature:
```bash
behave features/quote_management.feature
```

Run with tags:
```bash
behave --tags=@smoke
```

## Adding New Tests

1. **Create/Update Feature File**: Add scenario in `features/`
2. **Reuse Steps**: Check existing steps in `features/steps/`
3. **Add Locators**: Add new locators to `locators/` if needed
4. **Extend Page Objects**: Add methods to `pages/` if needed
5. **Update CHANGELOG.txt**: Document all changes

## Coding Standards

- Follow PEP 8 Python style guide
- Use descriptive method and variable names
- Keep page objects free of assertions
- Centralize all locators
- Reuse existing code wherever possible
- Separate concerns: features → steps → pages → locators
