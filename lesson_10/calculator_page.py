import re

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    """Класс для работы со страницей калькулятора."""

    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    RESULT = (By.CLASS_NAME, "screen")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу и ожидание элементов."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)

    def open(self) -> None:
        """Открывает страницу медленного калькулятора."""
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

    def set_delay(self, delay: int) -> None:
        """Устанавливает задержку вычисления.

        Args:
            delay: Задержка в секундах.
        """
        delay_input = self.wait.until(
            EC.visibility_of_element_located(self.DELAY_INPUT)
        )
        delay_input.clear()
        delay_input.send_keys(str(delay))

    def click_button(self, button: str) -> None:
        """Нажимает кнопку калькулятора.

        Args:
            button: Текст кнопки.
        """
        button_locator = (
            By.XPATH,
            f"//span[normalize-space()='{button}']"
        )
        element = self.wait.until(
            EC.element_to_be_clickable(button_locator)
        )
        element.click()

    def get_result(self) -> str:
        """Возвращает результат вычисления.

        Returns:
            str: Результат вычисления в виде строки.
        """
        def result_is_ready(driver: WebDriver) -> str | bool:
            text = driver.find_element(*self.RESULT).text.strip()
            return (
                text
                if re.fullmatch(r"-?\d+(?:\.\d+)?", text)
                else False
            )

        return self.wait.until(result_is_ready)
