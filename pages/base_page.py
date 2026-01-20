from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url.rstrip("/")

    def goto(self, path: str = "/"):
        url = f"{self.base_url}{path}"
        self.page.goto(url, wait_until="domcontentloaded")

    def expect_url_contains(self, fragment: str):
        expect(self.page).to_have_url(lambda url: fragment in url)

    def click_by_text(self, text: str):
        self.page.get_by_role("link", name=text).click()

    def screenshot(self, name: str):
        self.page.screenshot(path=f"artifacts/{name}.png", full_page=True)
