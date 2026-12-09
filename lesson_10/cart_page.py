from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    """Класс для работы с корзиной покупок."""

    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу корзины."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def checkout(self) -> None:
        """Нажимает кнопку перехода к оформлению заказа."""
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()

    def get_cart_items(self) -> list[str]:
        """Возвращает список товаров в корзине.

        Returns:
            list[str]: Названия и информация о товарах.
        """
        items = self.wait.until(
            EC.presence_of_all_elements_located(self.CART_ITEMS)
        )
        return [item.text for item in items]
