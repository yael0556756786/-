from pages.base_page import BasePage


class RestaurantPage(BasePage):

    RESTAURANT_CARD = "[data-test-id='restaurant-item-open-0']"
    ADD_TO_CART_BUTTON = "button.DishButton-GMmaH"
    SUBMIT_DISH_BUTTON = "[data-test-id='submitDishBtn']"
    FIRST_CHECKBOX = "[data-test-id='dishSubCheckbox']"
    CHECKOUT_BUTTON = "[data-test-id='checkout-button']"
    PAYMENT_PAGE_INDICATOR = "[data-test-id='payment-page'], .payment-page"

    def select_first_restaurant(self):
        self.page.wait_for_timeout(2000)
        self.page.locator(self.RESTAURANT_CARD).first.click()

    def add_item_to_cart(self):
        buttons = self.page.locator(self.ADD_TO_CART_BUTTON)
        buttons.first.click()
        try:
            self.page.locator(self.FIRST_CHECKBOX).first.wait_for(state="visible", timeout=3000)
            self.page.locator(self.FIRST_CHECKBOX).first.click()
        except Exception:
            pass
        self.wait_for(self.SUBMIT_DISH_BUTTON)
        self.click(self.SUBMIT_DISH_BUTTON)
        self.page.wait_for_timeout(1000)

    def add_multiple_items(self, count: int = 3):
        for i in range(count):
            self.add_item_to_cart()

    def go_to_checkout(self):
        self.page.locator(self.CHECKOUT_BUTTON).first.click()

    def is_on_payment_page(self):
        try:
            self.page.locator(self.PAYMENT_PAGE_INDICATOR).first.wait_for(state="visible", timeout=8000)
            return True
        except Exception:
            return False