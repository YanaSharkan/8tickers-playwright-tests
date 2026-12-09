from playwright.sync_api import Locator, Page


class BasePage:
    path = "/"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(self.path)
        return self

    def title(self) -> str:
        return self.page.title()

    def menu_link(self, name: str) -> Locator:
        return self.page.locator("header").get_by_role("link", name=name, exact=True)
