# tests/test_login.py
from pages.login_page import LoginPage
from utils.config import VALID_USERNAME, VALID_PASSWORD

def test_valid_login(driver):
    page = LoginPage(driver)
    page.open()
    page.login(VALID_USERNAME, VALID_PASSWORD)

    flash = page.get_flash_message()
    assert "You logged into a secure area!" in flash, f"Expected success message; got: {flash}"

def test_invalid_login(driver):
    page = LoginPage(driver)
    page.open()
    page.login("wronguser", "wrongpass")

    flash = page.get_flash_message()
    assert "Your username is invalid!" in flash or "Your password is invalid!" in flash, f"Expected invalid credentials message; got: {flash}"
