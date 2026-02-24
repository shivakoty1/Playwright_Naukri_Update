from pageObjects.naukriLoginPage import LoginPage
from test_data.userData import userData


def test_generate_session(browser_instance):
    login = LoginPage(browser_instance)
    login.click_login_button()
    login.login(userData.usr, userData.pwd)