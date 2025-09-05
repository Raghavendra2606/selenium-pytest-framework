# pages/login_page.py
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import BASE_URL

class LoginPage(BasePage):
    URL = "/login"
    USER = (By.ID, "username")
    PASS = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button.radius")
    FLASH = (By.ID, "flash")  # shows success or error message

    def __init__(self, driver):
        super().__init__(driver, base_url=BASE_URL)

    def open(self):
        self.visit(self.URL)

    def login(self, username: str, password: str):
        self.type(self.USER, username)
        self.type(self.PASS, password)
        self.click(self.LOGIN_BUTTON)

    def get_flash_message(self) -> str:
        return self.get_text(self.FLASH).strip()
