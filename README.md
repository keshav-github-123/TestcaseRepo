# Test Automation Framework

## Overview
This is a BDD (Behavior-Driven Development) test automation framework using Python, Behave, and Selenium with Page Object Model (POM) design pattern.

## Repository Structure

```
repo/
├── features/                    # Feature files and step definitions
│   ├── quote_revision.feature  # Gherkin feature files
│   ├── steps/                  # Step definition implementations
│   │   └── quote_revision_steps.py
│   └── environment.py          # Behave hooks (setup/teardown)
├── pages/                      # Page Object Model classes
│   ├── base_page.py           # Base page with common methods
│   └── quote_revision_page.py # Page-specific logic
├── locators/                   # Centralized element locators
│   └── quote_revision_locators.py
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── CHANGELOG.txt              # Change tracking log
```

## Architecture

### Feature Files (`features/`)
- Contains Gherkin-style test scenarios
- Business-readable test descriptions
- Located in `features/*.feature`

### Step Implementations (`features/steps/`)
- Python implementations of Gherkin steps
- Contains test assertions and orchestration
- Links feature files to page objects

### Page Objects (`pages/`)
- Encapsulates page-specific UI interactions
- Separates test logic from UI logic
- One class per page/component

### Locators (`locators/`)
- Centralized element locators (XPath, CSS, ID, etc.)
- Easy maintenance when UI changes
- One class per page containing all its locators

### Environment (`features/environment.py`)
- Test setup and teardown hooks
- Browser initialization and cleanup
- Test context management

## Setup

1. Install Python 3.8+
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Ensure ChromeDriver is available or use webdriver-manager

## Running Tests

Run all tests:
```bash
behave
```

Run specific feature:
```bash
behave features/quote_revision.feature
```

Run with tags:
```bash
behave --tags=@smoke
```

## Adding New Tests

1. **Create/Update Feature File**: Add scenario in `features/*.feature`
2. **Implement Steps**: Add step definitions in `features/steps/*_steps.py`
3. **Add Page Methods**: Create methods in `pages/*_page.py`
4. **Define Locators**: Add locators in `locators/*_locators.py`
5. **Update CHANGELOG.txt**: Document all changes

## Best Practices

- **Reuse existing steps and page methods** before creating new ones
- **Keep responsibilities separated**: 
  - Feature files: Test descriptions (What)
  - Step files: Assertions and orchestration (How to verify)
  - Page files: UI interactions (How to interact)
  - Locator files: Element selectors (Where)
- **Do NOT duplicate logic**
- **Follow existing naming conventions**
- **Update CHANGELOG.txt for every modification**

## Configuration

- Browser settings: Modify `features/environment.py`
- Test URLs: Update in page objects or create config file
- Timeouts: Adjust in `pages/base_page.py`
