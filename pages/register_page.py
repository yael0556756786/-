from pages.base_page import BasePage


class RegisterPage(BasePage):

    FULL_NAME_INPUT = "input[name='fullName']"
    EMAIL_INPUT = "input[name='email']"
    PHONE_INPUT = "input[name='cellPhone']"
    AGREE_CHECKBOX = "input[id='agreeToTerms']"
    SUBMIT_BUTTON = "button[type='submit']"
    SUCCESS_POPUP = "h1.BrandingPageTitle-iHzPHg"

    def fill_registration_form(self, full_name, email, phone):
        self.wait_for(self.FULL_NAME_INPUT)
        self.fill(self.FULL_NAME_INPUT, full_name)
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.PHONE_INPUT, phone)
        self.page.locator(self.AGREE_CHECKBOX).check()

    def submit_form(self):
        self.click(self.SUBMIT_BUTTON)

    def is_register_modal_open(self):
        return self.is_visible(self.FULL_NAME_INPUT)

    def is_success_popup_visible(self):
        try:
            self.page.locator(self.SUCCESS_POPUP).wait_for(state="visible", timeout=8000)
            return True
        except Exception:
            return False