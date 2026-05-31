import pytest
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.10bis.co.il/next/"

@pytest.fixture(scope="function")
def browser_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context(viewport={"width": 1920, "height": 1080})
        page = context.new_page()
        page.goto(BASE_URL)
        page.wait_for_load_state("networkidle")
        yield page
        browser.close()