import uuid
import pytest
from pages.home_page import HomePage
from pages.register_page import RegisterPage


def generate_email():
    return f"test_{uuid.uuid4().hex[:8]}@test.com"


class TestRegistration:

    def test_register_popup_appears(self, browser_page):
        home = HomePage(browser_page)
        home.open_register_modal()

        register = RegisterPage(browser_page)
        assert register.is_register_modal_open(), \
            "❌ חלון ההרשמה לא נפתח"

        register.fill_registration_form(
            full_name="טסט אוטומציה",
            email=generate_email(),
            phone="0501234567"
        )

        register.submit_form()

        assert register.is_success_popup_visible(), \
            "❌ ה-popup לא הופיע"

        print("✅ טסט הרשמה עבר בהצלחה!")