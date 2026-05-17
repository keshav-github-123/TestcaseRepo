"""
Behave environment configuration
Hooks for before/after scenario, feature, and test run
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


def before_all(context):
    """Setup before all tests"""
    context.config.setup_logging()


def before_scenario(context, scenario):
    """Setup before each scenario"""
    chrome_options = Options()
    # Uncomment for headless mode
    # chrome_options.add_argument('--headless')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--start-maximized')

    context.driver = webdriver.Chrome(options=chrome_options)
    context.driver.implicitly_wait(10)


def after_scenario(context, scenario):
    """Cleanup after each scenario"""
    if hasattr(context, 'driver'):
        context.driver.quit()


def after_all(context):
    """Cleanup after all tests"""
    pass
