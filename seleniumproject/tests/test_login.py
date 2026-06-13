from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def setup_driver():
    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        )
    )
    driver.maximize_window()
    return driver


def test_google_title():
    driver = setup_driver()
    driver.get("https://www.google.com")
    assert "Google" in driver.title
    driver.quit()


def test_google_url():
    driver = setup_driver()
    driver.get("https://www.google.com")
    assert "google" in driver.current_url
    driver.quit()


def test_google_search_box_present():
    driver = setup_driver()
    driver.get("https://www.google.com")
    search_box = driver.find_element("name", "q")
    assert search_box.is_displayed()
    driver.quit()


def test_google_page_source():
    driver = setup_driver()
    driver.get("https://www.google.com")
    assert "Google" in driver.page_source
    driver.quit()


def test_google_window_maximized():
    driver = setup_driver()
    driver.get("https://www.google.com")
    width = driver.get_window_size()["width"]
    assert width > 1000
    driver.quit()


def test_google_refresh():
    driver = setup_driver()
    driver.get("https://www.google.com")
    driver.refresh()
    assert "Google" in driver.title
    driver.quit()


def test_google_current_url():
    driver = setup_driver()
    driver.get("https://www.google.com")
    assert driver.current_url.startswith("https")
    driver.quit()


def test_google_page_title_length():
    driver = setup_driver()
    driver.get("https://www.google.com")
    assert len(driver.title) > 3
    driver.quit()


def test_google_body_tag():
    driver = setup_driver()
    driver.get("https://www.google.com")
    body = driver.find_element("tag name", "body")
    assert body.is_displayed()
    driver.quit()


def test_google_logo_exists():
    driver = setup_driver()
    driver.get("https://www.google.com")
    images = driver.find_elements("tag name", "img")
    assert len(images) > 0
    driver.quit()