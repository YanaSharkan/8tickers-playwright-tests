from pages.base_page import BasePage


class HomePage(BasePage):
    path = "/"

    @property
    def heading(self):
        return self.page.get_by_role("heading", name="Find undervalued stocks in seconds.")

    @property
    def open_screener_link(self):
        return self.page.get_by_role("link", name="Open the screener")
