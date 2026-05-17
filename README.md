# Test Automation Framework

## Framework Structure

This is a BDD (Behavior-Driven Development) test automation framework using Python with Behave.

### Directory Structure

```
repo/
├── features/                  # BDD feature files
│   ├── steps/                # Step definitions
│   └── *.feature             # Gherkin feature files
├── pages/                    # Page Object Model classes
├── utils/                    # Utility functions and helpers
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Architecture Principles

- **Feature Files**: Gherkin-based test scenarios describing behavior
- **Step Definitions**: Implementation of Gherkin steps with assertions
- **Page Objects**: UI interaction logic and locator management
- **Utils**: Shared utilities (config, helpers, fixtures)

## Responsibilities

- **Feature Files** (`features/*.feature`): Test descriptions in plain English
- **Step Layer** (`features/steps/*.py`): Test assertions and step implementations
- **Page Layer** (`pages/*.py`): UI interactions and element selectors
- **Utils** (`utils/*.py`): Configuration, helpers, and shared utilities

## Running Tests

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
behave

# Run specific feature
behave features/quote_revision.feature

# Run with tags
behave --tags=@smoke
```

## Adding New Tests

1. Create feature file in `features/` directory
2. Implement step definitions in `features/steps/`
3. Create page objects in `pages/` if needed
4. Update CHANGELOG.txt with all modifications
