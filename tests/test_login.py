"""
Test Case: User Login Functionality

===========================================
Test Steps
===========================================

Test Case 1: Verify Login with Invalid Credentials
--------------------------------------------------
1. Open the application in the browser.
2. Navigate to the "My Account" menu on the Home page.
3. Click on the "Login" link.
4. Enter an invalid email address and password.
5. Click on the "Login" button.
6. Verify that an error message appears indicating invalid credentials.

Expected Result:
----------------
An error message should be displayed, and the user should not be logged in.


Test Case 2: Verify Login with Valid Credentials
------------------------------------------------
1. Open the application in the browser.
2. Navigate to the "My Account" menu on the Home page.
3. Click on the "Login" link.
4. Enter a valid email address and password.
5. Click on the "Login" button.
6. Verify that the "My Account" page is displayed after successful login.

Expected Result:
----------------
The "My Account" page should appear, confirming a successful login.
"""

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from config import Config
from playwright.sync_api import expect
import pytest


@pytest.mark.sanity
@pytest.mark.regression
def test_invalid_login(page):
    home_page = HomePage(page)
    login_page = LoginPage(page)

    config = Config()
    home_page.click_my_account()
    home_page.click_login()
    login_page.login(config.invalid_email, config.invalid_password)
    login_error_msg = login_page.get_login_error()
    expect(login_error_msg).to_contain_text('Warning: No match for E-Mail Address and/or Password.')


@pytest.mark.sanity
@pytest.mark.regression
def test_valid_login(page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)
    config = Config()
    home_page.click_my_account()
    home_page.click_login()
    login_page.login(config.email, config.password)
    print(my_account_page.get_page_title())
    assert my_account_page.get_page_title().title() == 'My Account'
