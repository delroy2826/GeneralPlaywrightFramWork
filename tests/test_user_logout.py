from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from config import Config
from pages.logout_page import LogoutPage
from playwright.sync_api import expect
import pytest


@pytest.mark.sanity
@pytest.mark.regression
def test_user_logout(page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)
    logout_page = LogoutPage(page)
    config = Config()
    home_page.click_my_account()
    home_page.click_login()
    login_page.login(config.email, config.password)
    print(my_account_page.get_page_title())
    assert my_account_page.get_page_title().title() == 'My Account'
    my_account_page.click_logout()
    assert my_account_page.get_page_title() == 'Account Logout'
    logout_page.click_continue()
    assert home_page.get_home_page_title() == 'Your Store'
