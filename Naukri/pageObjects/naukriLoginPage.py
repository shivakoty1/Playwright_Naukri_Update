# pages/login_page.py
from playwright.sync_api import expect
from NaukriObjects import element_objects
#from tests.conftest import browser


class LoginPage:

    def __init__(self, page):
        self.page = page
        self.context = page.context   # ✅ FIX
        self.login_button = page.locator(element_objects.objLoginLocator)
        self.login_wrapper = page.locator(element_objects.objLoginWrapper)
        self.username = page.get_by_placeholder("Enter your active Email ID / Username")   # replace with actual
        self.password = page.get_by_placeholder("Enter your password")   # replace with actual
        self.submit = page.locator("button[type='submit']")       # replace with actual



    def click_login_button(self):
        self.login_button.click()
        expect(self.login_wrapper).to_be_visible(timeout=10000)

    def login(self, user, pwd):
        self.username.fill(user)
        self.password.fill(pwd)
        self.submit.click()

        self.page.wait_for_timeout(10000)
        self.page.context.storage_state(
            path="C:\\Playwright\\Naukri\\Resources\\auth.json"
        )
        print("Session saved successfully ✅")


