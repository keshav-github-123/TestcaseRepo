"""Configuration settings for test automation"""


class Config:
    """Configuration class for test settings"""

    # Browser settings
    BROWSER = "chrome"
    HEADLESS = False
    IMPLICIT_WAIT = 10
    EXPLICIT_WAIT = 10

    # Application URLs
    BASE_URL = "https://customer-portal.example.com"
    LOGIN_URL = f"{BASE_URL}/login"

    # Test credentials
    VALID_USERNAME = "test_user@example.com"
    VALID_PASSWORD = "Test@1234"

    # Test data
    NEW_COVERAGE_AMOUNT = "500000"
