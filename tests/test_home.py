import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.smoke
def test_home_page_opens(page):
    home = HomePage(page)
    home.open()

    expect(page).to_have_title(re.compile("8tickers"))
    expect(home.heading).to_be_visible()
    expect(home.open_screener_link).to_be_visible()
