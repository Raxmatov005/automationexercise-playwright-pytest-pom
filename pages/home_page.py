from playwright.sync_api import expect
from .base_page import BasePage

class HomePage(BasePage):
    def open(self):
        self.goto("/")
        # Site loads a banner; ensure page is responsive
        expect(self.page.locator("body")).to_be_visible()

    def go_to_signup_login(self):
        # 'Signup / Login' is in header
        self.page.get_by_role("link", name="Signup / Login").click()
