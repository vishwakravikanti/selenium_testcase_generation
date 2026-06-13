import pytest

def test_google(driver):

    driver.get("https://www.google.com")

    assert "Google" in driver.title


import pytest

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call":

        driver = item.funcargs.get("driver")

        if report.failed and driver:

            screenshot = f"screenshots/{item.name}.png"

            driver.save_screenshot(screenshot)


from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pytest

@pytest.fixture
def driver():

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        )
    )

    driver.maximize_window()

    yield driver

    driver.quit()