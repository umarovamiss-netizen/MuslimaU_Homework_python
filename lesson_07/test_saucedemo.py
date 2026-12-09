from selenium import webdriver

from login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_page import CheckoutPage


def test_saucedemo():
    driver = webdriver.Firefox()

    try:
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        inventory_page = InventoryPage(driver)
        inventory_page.add_backpack()
        inventory_page.add_t_shirt()
        inventory_page.add_onesie()
        inventory_page.open_cart()

        cart_page = CartPage(driver)
        cart_items = cart_page.get_cart_items()

        assert len(cart_items) == 3

        cart_page.checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.fill_form("Test", "User", "12345")
        checkout_page.continue_checkout()

        total = checkout_page.get_total()

    finally:
        driver.quit()

    assert total == "Total: $58.29"
