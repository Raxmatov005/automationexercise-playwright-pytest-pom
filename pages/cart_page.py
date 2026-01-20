from playwright.sync_api import expect
from .base_page import BasePage

class CartPage(BasePage):
    def verify_cart_has_at_least_n_items(self, n: int = 2):
        rows = self.page.locator("table#cart_info_table tbody tr")
        expect(rows.first).to_be_visible()
        count = rows.count()
        assert count >= n, f"Expected at least {n} items in cart, but found {count}"

    def proceed_to_checkout(self):
        self.page.get_by_text("Proceed To Checkout").click()
