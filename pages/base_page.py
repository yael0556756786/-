class BasePage:
    """
    כל הפונקציות הגנריות שכל דף משתמש בהן.
    במקום לחזור על אותו קוד בכל דף - כותבים פה פעם אחת.
    """

    def __init__(self, page):
        self.page = page

    def click(self, selector):
        self.page.locator(selector).click()

    def fill(self, selector, text):
        self.page.locator(selector).fill(text)

    def is_visible(self, selector) -> bool:
        return self.page.locator(selector).is_visible()

    def wait_for(self, selector, timeout=10000):
        self.page.locator(selector).wait_for(state="visible", timeout=timeout)

    def get_text(self, selector) -> str:
        return self.page.locator(selector).inner_text()
