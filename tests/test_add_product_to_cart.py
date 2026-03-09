from config import Config
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
from playwright.sync_api import expect
import pytest


@pytest.mark.sanity
def test_product_add_to_cart(page):
    home_page = HomePage(page)
    search_results_page = SearchResultsPage(page)
    product_page = ProductPage(page)
    product_name = Config.product_name
    home_page.enter_product_name(product_name)
    home_page.click_search()
    assert search_results_page.get_search_results_page_header().is_visible()
    assert search_results_page.is_product_exist(product_name).is_visible()
    search_results_page.select_product(product_name)
    product_page.add_product_to_cart(str(2))
    assert product_page.get_confirmation_message().is_visible()
