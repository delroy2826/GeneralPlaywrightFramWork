"""
Test Case: User Registration Functionality

===========================================
Test Steps
===========================================

1. Open the application in the browser.
2. Navigate to the "My Account" menu and click on "Register".
3. Enter user details:
   - First Name
   - Last Name
   - Email
   - Telephone Number
   - Password and Confirm Password
4. Accept the Privacy Policy checkbox.
5. Click on the "Continue" button.
6. Verify that the account creation confirmation message is displayed.

Expected Result:
----------------
After submitting valid details, the system should display the message:
"Your Account Has Been Created!"
"""
from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from utilities.random_data_util import RandomDataUtil
from playwright.sync_api import expect
import pytest


@pytest.mark.sanity
@pytest.mark.regression
def test_usr_registration(page):
    home_page = HomePage(page)
    registration_page = RegistrationPage(page)
    radom_data_util = RandomDataUtil()

    home_page.click_my_account()
    home_page.click_register()

    registration_page.set_first_name(radom_data_util.get_first_name())
    registration_page.set_last_name(radom_data_util.get_last_name())
    registration_page.set_email(radom_data_util.get_email())
    registration_page.set_telephone(radom_data_util.get_phone_number())
    password = radom_data_util.get_password(10)
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)
    registration_page.set_privacy_policy()
    registration_page.click_continue()
    confirmation_message = registration_page.get_confirmation_msg()
    print(confirmation_message)
    expect(confirmation_message).to_contain_text('Your Account Has Been Created!')
