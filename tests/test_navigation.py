import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.parametrize("name, path, heading", [
    ("News", "/news", "News"),
    ("Earnings", "/earnings", "Earnings Calendar"),
    ("Insider", "/insider-transactions", "Insider Transactions"),
    ("Economic Calendar", "/economic-calendar", "Economic Calendar"),
    ("Screener", "/screener", "Screener"),
], ids=["news", "earnings", "insider", "economic-calendar", "screener"])
@pytest.mark.smoke
def test_menu_link_opens_page(page, name, path, heading):
    home = HomePage(page)
    home.open()
    home.menu_link(name).click()
    expect(page).to_have_url(re.compile(f"{path}$"))
    page_heading = page.get_by_role("heading", level=1)
    expect(page_heading).to_have_text(heading)
