import allure
from selenium import webdriver

from cart_page import CartPage
from checkout_page import CheckoutPage
from inventory_page import InventoryPage
from login_page import LoginPage


@allure.title("Проверка оформления заказа в SauceDemo")
@allure.description(
    "Проверка авторизации, добавления трех товаров "
    "в корзину и оформления заказа."
)
@allure.feature("Интернет-магазин SauceDemo")
@allure.severity(allure.severity_level.CRITICAL)
def test_saucedemo():
    """Проверяет полный процесс оформления заказа."""

    driver = webdriver.Firefox()

    try:
        with allure.step("Открыть страницу авторизации"):
            login_page = LoginPage(driver)
            login_page.open()

        with allure.step("Авторизоваться под standard_user"):
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавить товары в корзину"):
            inventory_page = InventoryPage(driver)
            inventory_page.add_backpack()
            inventory_page.add_t_shirt()
            inventory_page.add_onesie()

        with allure.step("Открыть корзину"):
            inventory_page.open_cart()

        with allure.step("Получить список товаров"):
            cart_page = CartPage(driver)
            cart_items = cart_page.get_cart_items()

        with allure.step("Проверить количество товаров в корзине"):
            assert len(cart_items) == 3

        with allure.step("Перейти к оформлению заказа"):
            cart_page.checkout()

        with allure.step("Заполнить форму покупателя"):
            checkout_page = CheckoutPage(driver)
            checkout_page.fill_form("Test", "User", "12345")

        with allure.step("Продолжить оформление заказа"):
            checkout_page.continue_checkout()

        with allure.step("Получить итоговую стоимость"):
            total = checkout_page.get_total()

        with allure.step("Проверить итоговую сумму $58.29"):
            assert total == "Total: $58.29"

    finally:
        driver.quit()
