from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    BACKPACK_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")
    T_SHIRT_BUTTON = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    ONESIE_BUTTON = (By.ID, "add-to-cart-sauce-labs-onesie")
    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_backpack(self):
        self.wait.until(
            EC.element_to_be_clickable(self.BACKPACK_BUTTON)
        ).click()

    def add_t_shirt(self):
        self.wait.until(
            EC.element_to_be_clickable(self.T_SHIRT_BUTTON)
        ).click()

    def add_onesie(self):
        self.wait.until(
            EC.element_to_be_clickable(self.ONESIE_BUTTON)
        ).click()

    def open_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CART_BUTTON)
        ).click()
