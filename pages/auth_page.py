import random
import string
from playwright.sync_api import expect
from .base_page import BasePage

class AuthPage(BasePage):
    def _random_email(self) -> str:
        suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
        return f"qa_{suffix}@example.com"

    def register_new_user(self, name: str = "Test User") -> str:
        # Assumes we're already on /login
        expect(self.page.get_by_text("New User Signup!")).to_be_visible()

        email = self._random_email()
        self.page.get_by_placeholder("Name").fill(name)
        self.page.locator('input[data-qa="signup-email"]').fill(email)
        self.page.get_by_role("button", name="Signup").click()

        # Account information
        expect(self.page.get_by_text("Enter Account Information")).to_be_visible()

        # Title
        self.page.locator("#id_gender1").check()

        # Password
        self.page.locator('input[data-qa="password"]').fill("StrongPass123!")

        # DOB (simple selection)
        self.page.locator('select[data-qa="days"]').select_option("10")
        self.page.locator('select[data-qa="months"]').select_option("5")
        self.page.locator('select[data-qa="years"]').select_option("1999")

        # Address information
        self.page.locator('input[data-qa="first_name"]').fill("Test")
        self.page.locator('input[data-qa="last_name"]').fill("Automation")
        self.page.locator('input[data-qa="company"]').fill("QA Lab")
        self.page.locator('input[data-qa="address"]').fill("1 Test Street")
        self.page.locator('input[data-qa="address2"]').fill("Apt 1")
        self.page.locator('select[data-qa="country"]').select_option("United States")
        self.page.locator('input[data-qa="state"]').fill("CA")
        self.page.locator('input[data-qa="city"]').fill("Los Angeles")
        self.page.locator('input[data-qa="zipcode"]').fill("90001")
        self.page.locator('input[data-qa="mobile_number"]').fill("1234567890")

        self.page.get_by_role("button", name="Create Account").click()

        # Verify created
        expect(self.page.get_by_text("Account Created!")).to_be_visible()
        self.page.get_by_role("link", name="Continue").click()

        # After continue, sometimes an ad iframe appears; close if present
        self._dismiss_possible_ad()

        # Verify logged in
        expect(self.page.get_by_text("Logged in as")).to_be_visible()

        return email

    def _dismiss_possible_ad(self):
        # Best-effort: ad may block clicks in some environments
        try:
            self.page.locator("iframe[id^='aswift_']").first.wait_for(timeout=1500)
            # If ad exists, try to click close button in any visible layer
            close = self.page.locator("button[aria-label='Close']").first
            if close.is_visible():
                close.click()
        except Exception:
            pass

    def logout(self):
        self.page.get_by_role("link", name="Logout").click()
        expect(self.page.get_by_text("Login to your account")).to_be_visible()
