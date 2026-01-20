from playwright.sync_api import expect
from .base_page import BasePage

class CheckoutPage(BasePage):
    def verify_checkout_page(self):
        expect(self.page.get_by_text("Address Details")).to_be_visible()
        expect(self.page.get_by_text("Review Your Order")).to_be_visible()

    def place_order(self, comment: str = "Automated order"):
        # Add comment
        self.page.locator("textarea[name='message']").fill(comment)
        self.page.get_by_role("link", name="Place Order").click()

    def pay(self):
        # Payment page
        expect(self.page.get_by_role("heading", name="Payment")).to_be_visible()

        self.page.locator('input[data-qa="name-on-card"]').fill("Test Automation")
        self.page.locator('input[data-qa="card-number"]').fill("4111111111111111")
        self.page.locator('input[data-qa="cvc"]').fill("123")
        self.page.locator('input[data-qa="expiry-month"]').fill("12")
        self.page.locator('input[data-qa="expiry-year"]').fill("2030")

        self.page.locator('button[data-qa="pay-button"]').click()

    def verify_order_success(self):
        # Success message can vary; check typical confirmation
        expect(self.page.get_by_text("Order Placed!")).to_be_visible()
