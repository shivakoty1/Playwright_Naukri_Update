import re
from playwright.sync_api import expect
from NaukriObjects import element_objects


class NaukriUpdateProfile:

    def __init__(self, page):
        self.page = page

    def update_profile(self):
        expect(self.page).to_have_url(re.compile(".*mnjuser/homepage.*"))
        # expect(page.locator("text=Logout")).to_be_visible()
        assert re.search("mnjuser/homepage", self.page.url), \
            f"Expected homepage URL but got {self.page.url}"

        # Explicit assert for Logout visibility
        self.page.locator(element_objects.objDrawerWrapperLocator).click()

        logout_visible = self.page.locator("text=Logout").is_visible()
        print(f"Logout visibility status: {logout_visible}")

        # assert logout_visible, "Logout button not visible. Login might have failed."
       # assert self.page.locator("text=Logout").is_visible(), \
#"Logout button not visible. Login might have failed."
        self.page.get_by_role("link", name="View & Update Profile").click()
        print(self.page.get_by_text("editOneTheme", exact=True).count())
        # page.locator('em.icon.edit').click()
        self.page.get_by_role("emphasis").filter(has_text="editOneTheme").click()
        # page.get_by_placeholder('Select month').fill('2')
        self.page.get_by_role("textbox", name="Select month").click()
        self.page.get_by_role("link", name="3 Months").click()
        self.page.get_by_role("button", name="Save").click()
        self.page.locator(element_objects.objUpdateSuccessfulLocator).click()
        #self.page.wait_for_timeout
        self.page.get_by_role("emphasis").filter(has_text="editOneTheme").click()
        self.page.get_by_role("textbox", name="Select month").click()
        self.page.get_by_role("link", name="1 Months").click()
        self.page.get_by_role("button", name="Save").click()
        self.page.wait_for_timeout(1000)
        #self.page.locator(".lightbox.profileEditDrawer.profileUpdatedProLayer > .crossLayer > .icon").click()
        print("Profile updated successfully ")
