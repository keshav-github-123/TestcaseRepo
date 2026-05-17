"""Behave environment setup and teardown hooks"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.config import Config


def before_all(context):
    """Runs once before all tests"""
    pass


def before_scenario(context, scenario):
    """Runs before each scenario"""
    # Initialize WebDriver
    if Config.BROWSER.lower() == "chrome":
        options = webdriver.ChromeOptions()
        if Config.HEADLESS:
            options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        service = Service(ChromeDriverManager().install())
        context.driver = webdriver.Chrome(service=service, options=options)

    context.driver.maximize_window()
    context.driver.implicitly_wait(Config.IMPLICIT_WAIT)


def after_scenario(context, scenario):
    """Runs after each scenario"""
    if hasattr(context, 'driver'):
        context.driver.quit()


def after_all(context):
    """Runs once after all tests"""
    pass
