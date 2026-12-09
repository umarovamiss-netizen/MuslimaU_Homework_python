import allure
from selenium import webdriver

from calculator_page import CalculatorPage


@allure.title("Проверка работы калькулятора")
@allure.description(
    "Проверка сложения двух чисел с использованием "
    "медленного калькулятора."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_calculator():
    """Проверяет сложение чисел 7 и 8."""

    driver = webdriver.Chrome()
    page = CalculatorPage(driver)

    try:
        with allure.step("Открыть страницу калькулятора"):
            page.open()

        with allure.step("Установить задержку 45 секунд"):
            page.set_delay(45)

        with allure.step("Ввести первое число 7"):
            page.click_button("7")

        with allure.step("Нажать кнопку сложения"):
            page.click_button("+")

        with allure.step("Ввести второе число 8"):
            page.click_button("8")

        with allure.step("Нажать кнопку равно"):
            page.click_button("=")

        with allure.step("Получить результат вычисления"):
            result = page.get_result()

        with allure.step("Проверить, что результат равен 15"):
            assert result == "15"

    finally:
        driver.quit()
