# conftest.py
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from utils.config import HEADLESS

@pytest.fixture(scope="session")
def base_url():
    from utils.config import BASE_URL
    return BASE_URL

@pytest.fixture
def driver(request):
    options = Options()
    if HEADLESS:
        # fallback: try new headless if supported, else just --headless
        try:
            options.add_argument("--headless=new")
        except:
            options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    # install and use chromedriver that matches local Chrome via webdriver-manager
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(5)
    driver.maximize_window()

    yield driver

    # teardown + screenshot on failure
    # pytest sets request.node.rep_call via hook below
    try:
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
            screenshots_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            file_path = os.path.join(screenshots_dir, f"{request.node.name}.png")
            driver.save_screenshot(file_path)
            print(f"Screenshot saved to {file_path}")
    except Exception as e:
        print("Error saving screenshot:", e)
    driver.quit()

# store reports on node so fixtures can inspect them
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
