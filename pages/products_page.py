from playwright.sync_api import expect
from .base_page import BasePage

class ProductsPage(BasePage):
    def open(self):
        self.page.get_by_role("link", name="Products").click()
        expect(self.page.get_by_text("All Products")).to_be_visible()

    def add_first_n_products_to_cart(self, n: int = 2):
        # Hover + click 'Add to cart' on first N products
        products = self.page.locator(".product-image-wrapper")
        expect(products.first).to_be_visible()

        for i in range(n):
            card = products.nth(i)
            card.scroll_into_view_if_needed()
            card.hover()
            # 'Add to cart' button inside overlay
            card.locator("a.add-to-cart").first.click()
            # Modal appears -> click Continue Shopping unless last item
            if i < n - 1:
                self.page.get_by_role("button", name="Continue Shopping").click()
            else:
                self.page.get_by_role("link", name="View Cart").click()
