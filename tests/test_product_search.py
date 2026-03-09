from config import Config
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
import pytest
from playwright.sync_api import expect


@pytest.mark.sanity
def test_product_search(page):
    home_page = HomePage(page)
    search_results_page = SearchResultsPage(page)
    product_name = Config.product_name
    home_page.enter_product_name(product_name)
    home_page.click_search()
    assert search_results_page.get_search_results_page_header().is_visible()
    assert search_results_page.is_product_exist(product_name).is_visible()
