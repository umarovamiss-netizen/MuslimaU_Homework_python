from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    """Класс для работы со страницей оформления заказа."""

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу оформления заказа."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_form(
        self,
        first_name: str,
        last_name: str,
        postal_code: str
    ) -> None:
        """Заполняет форму оформления заказа.

        Args:
            first_name: Имя покупателя.
            last_name: Фамилия покупателя.
            postal_code: Почтовый индекс.
        """
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        ).send_keys(first_name)

        self.driver.find_element(
            *self.LAST_NAME
        ).send_keys(last_name)

        self.driver.find_element(
            *self.POSTAL_CODE
        ).send_keys(postal_code)

    def continue_checkout(self) -> None:
        """Нажимает кнопку продолжения оформления заказа."""
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        ).click()

    def get_total(self) -> str:
        """Возвращает итоговую стоимость заказа.

        Returns:
            str: Итоговая стоимость заказа.
        """
        total = self.wait.until(
            EC.visibility_of_element_located(self.TOTAL)
        )
        return total.text
