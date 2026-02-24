from playwright.sync_api import Playwright,expect
#from NaukriObjects import element_objects
import pytest


@pytest.fixture(scope="session")
def browser(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    yield browser
    browser.close()

@pytest.fixture(scope='session')
def browser_instance(browser):
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.naukri.com/")
    return page

@pytest.fixture
def authenticated_page(browser):
    context = browser.new_context(storage_state="C:\\Playwright\\Naukri\\Resources\\auth.json")
    page = context.new_page()
    page.goto("https://www.naukri.com/mnjuser/homepage")
    yield page
    context.close()
