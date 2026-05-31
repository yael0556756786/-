from pages.base_page import BasePage


class HomePage(BasePage):

    REGISTER_BUTTON = "[data-test-id='homeHeader-openSignUp']"
    CITY_SEARCH_INPUT = "input[placeholder*='לאן']"

    def open_register_modal(self):
        self.wait_for(self.REGISTER_BUTTON)
        self.click(self.REGISTER_BUTTON)

    def search_city(self, city_name: str):
        self.wait_for(self.CITY_SEARCH_INPUT)
        self.click(self.CITY_SEARCH_INPUT)
        self.page.wait_for_timeout(1000)
        self.fill(self.CITY_SEARCH_INPUT, city_name)
        self.page.wait_for_timeout(2000)

    def select_city_from_dropdown(self, city_name: str):
        option = self.page.locator("li").filter(has_text="יוני 1").first
        option.wait_for(state="visible", timeout=8000)
        option.click()
        self.page.wait_for_timeout(1000)
        self.page.keyboard.press("Enter")

    def open_side_menu(self):
        self.page.locator("button[aria-label], .hamburger, .menu-button").first.click()