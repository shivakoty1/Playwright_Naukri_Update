#from pageObjects.naukriLoginPage import LoginPage
from pageObjects.naukriUpdate import NaukriUpdateProfile


def test_update_naukri_profile(authenticated_page):
      update = NaukriUpdateProfile(authenticated_page)
      update.update_profile()