# pages/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, base_url=None, timeout=10):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def visit(self, path=""):
        url = f"{self.base_url}{path}" if self.base_url else path
        self.driver.get(url)

    def find(self, locator):
        """locator is a tuple (By.SOMETHING, 'value')"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        el = self.find(locator)
        el.click()

    def type(self, locator, text):
        el = self.find(locator)
        el.clear()
        el.send_keys(text)

    def is_visible(self, locator):
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except:
            return False

    def get_text(self, locator):
        try:
            return self.find(locator).text
        except:
            return ""
