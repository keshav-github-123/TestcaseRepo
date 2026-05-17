"""
Behave environment setup and teardown
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


def before_all(context):
    """Setup before all tests"""
    context.base_url = context.config.userdata.get("base_url", "https://customer-portal.example.com")


def before_scenario(context, scenario):
    """Setup before each scenario"""
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")

    # Uncomment for headless mode
    # chrome_options.add_argument("--headless")

    context.driver = webdriver.Chrome(options=chrome_options)
    context.driver.get(context.base_url)
    context.driver.implicitly_wait(10)


def after_scenario(context, scenario):
    """Cleanup after each scenario"""
    if hasattr(context, 'driver'):
        context.driver.quit()


def after_all(context):
    """Cleanup after all tests"""
    pass
