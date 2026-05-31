import pytest
from pages.home_page import HomePage
from pages.restaurant_page import RestaurantPage


class TestOrderFlow:

    CITY = "רחבת יוני 1 אופקים"
    ITEMS_TO_ADD = 3

    def test_order_flow_without_payment(self, browser_page):
        home = HomePage(browser_page)

        home.search_city(self.CITY)
        home.select_city_from_dropdown(self.CITY)
        print(f"✅ עיר '{self.CITY}' נבחרה")

        restaurant = RestaurantPage(browser_page)
        restaurant.select_first_restaurant()
        print("✅ מסעדה נבחרה")

        restaurant.add_multiple_items(count=self.ITEMS_TO_ADD)
        print(f"✅ {self.ITEMS_TO_ADD} מנות נוספו לסל")

        restaurant.go_to_checkout()

        assert restaurant.is_on_payment_page(), \
            "❌ לא הגענו לדף התשלום"

        print("✅ הגענו לדף התשלום - לא בוצע תשלום!")