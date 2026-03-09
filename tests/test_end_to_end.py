from playwright.sync_api import expect

from config import Config
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from pages.product_page import ProductPage
from pages.registration_page import RegistrationPage
from pages.search_results_page import SearchResultsPage
from utilities.random_data_util import RandomDataUtil
import pytest


@pytest.mark.end_to_end
@pytest.mark.regression
def test_end_to_end(page):
    registered_email, registered_password = perform_registration(page)
    perform_logout(page)
    perform_login(registered_email, registered_password, page)
    perform_add_product_to_cart(page)
    verify_shopping_cart(page)


def perform_registration(page):
    home_page = HomePage(page)
    registration_page = RegistrationPage(page)
    radom_data_util = RandomDataUtil()

    home_page.click_my_account()
    home_page.click_register()

    registration_page.set_first_name(radom_data_util.get_first_name())
    registration_page.set_last_name(radom_data_util.get_last_name())
    emailid = radom_data_util.get_email()
    registration_page.set_email(emailid)
    registration_page.set_telephone(radom_data_util.get_phone_number())
    password = radom_data_util.get_password(10)
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)
    registration_page.set_privacy_policy()
    registration_page.click_continue()
    confirmation_message = registration_page.get_confirmation_msg()
    print(confirmation_message)
    expect(confirmation_message).to_contain_text('Your Account Has Been Created!')
    return emailid, password


def perform_logout(page):
    my_account_page = MyAccountPage(page)
    my_account_page.click_logout()
    assert my_account_page.get_page_title() == 'Account Logout'


def perform_login(registered_email, registered_password, page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)
    home_page.click_my_account()
    home_page.click_login()
    login_page.login(registered_email, registered_password)
    print(my_account_page.get_page_title())
    assert my_account_page.get_page_title().title() == 'My Account'


def perform_add_product_to_cart(page):
    home_page = HomePage(page)
    search_results_page = SearchResultsPage(page)
    product_page = ProductPage(page)
    product_name = Config.product_name
    home_page.enter_product_name(product_name)
    home_page.click_search()
    assert search_results_page.get_search_results_page_header().is_visible()
    assert search_results_page.is_product_exist(product_name).is_visible()
    search_results_page.select_product(product_name)
    product_page.add_product_to_cart(str(1))


def verify_shopping_cart(page):
    product_page = ProductPage(page)
    product_page.click_items_to_navigate_to_cart()
    shopping_cart = product_page.click_view_cart()
    config = Config()
    expect(shopping_cart.get_total_price()).to_have_text(config.total_price)
