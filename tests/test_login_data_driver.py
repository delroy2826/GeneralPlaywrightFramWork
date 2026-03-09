from pages.home_page import HomePage
from pages.login_page import LoginPage
from playwright.sync_api import expect
import pytest
from pages.my_account_page import MyAccountPage
from utilities.data_reader_util import read_json_data, read_excel_data, read_csv_data

jsondata = read_json_data('testdata\\logindata.json')
exceldata = read_excel_data('testdata\\logindata.xlsx')
csvdata = read_csv_data('testdata\\logindata.csv')


@pytest.mark.datadriven
@pytest.mark.parametrize('email,password', [(jsondata[1][1], jsondata[1][2])])
def test_invalid_login(email, password, page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    home_page.click_my_account()
    home_page.click_login()
    login_page.login(email, password)
    login_error_msg = login_page.get_login_error()
    expect(login_error_msg).to_contain_text('Warning: No match for E-Mail Address and/or Password.')


@pytest.mark.datadriven
@pytest.mark.parametrize('email,password', [(jsondata[0][1], jsondata[0][2])])
def test_valid_login(email, password, page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)
    home_page.click_my_account()
    home_page.click_login()
    login_page.login(email, password)
    print(my_account_page.get_page_title())
    assert my_account_page.get_page_title().title() == 'My Account'


@pytest.mark.datadriven
@pytest.mark.parametrize('testName,email,password,expected', jsondata)
def test_user_login_json(testName, email, password, expected, page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    home_page.click_my_account()
    my_account_page = MyAccountPage(page)
    home_page.click_login()
    login_page.login(email, password)

    if expected == 'failure':
        login_error_msg = login_page.get_login_error()
        expect(login_error_msg).to_contain_text('Warning: No match for E-Mail Address and/or Password.')
    elif expected == 'success':
        assert my_account_page.get_page_title().title() == 'My Account'


@pytest.mark.datadriven
@pytest.mark.parametrize('testName,email,password,expected', exceldata)
def test_user_login_excel(testName, email, password, expected, page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    home_page.click_my_account()
    my_account_page = MyAccountPage(page)
    home_page.click_login()
    login_page.login(email, password)

    if expected == 'failure':
        login_error_msg = login_page.get_login_error()
        expect(login_error_msg).to_contain_text('Warning: No match for E-Mail Address and/or Password.')
    elif expected == 'success':
        assert my_account_page.get_page_title().title() == 'My Account'


@pytest.mark.datadriven
@pytest.mark.parametrize('testName,email,password,expected', csvdata)
def test_user_login_csv(testName, email, password, expected, page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    home_page.click_my_account()
    my_account_page = MyAccountPage(page)
    home_page.click_login()
    login_page.login(email, password)

    if expected == 'failure':
        login_error_msg = login_page.get_login_error()
        expect(login_error_msg).to_contain_text('Warning: No match for E-Mail Address and/or Password.')
    elif expected == 'success':
        assert my_account_page.get_page_title().title() == 'My Account'
