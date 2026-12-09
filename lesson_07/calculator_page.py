import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:

    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    RESULT = (By.CLASS_NAME, "screen")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)

    def open(self):
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )

    def set_delay(self, delay):
        delay_input = self.wait.until(
            EC.visibility_of_element_located(self.DELAY_INPUT)
        )
        delay_input.clear()
        delay_input.send_keys(str(delay))

    def click_button(self, button):
        button_locator = (
            By.XPATH,
            f"//span[normalize-space()='{button}']"
        )
        element = self.wait.until(
            EC.element_to_be_clickable(button_locator)
        )
        element.click()

    def get_result(self):
        def result_is_ready(driver):
            text = driver.find_element(*self.RESULT).text.strip()
            return text if re.fullmatch(r"-?\d+(?:\.\d+)?", text) else False

        return self.wait.until(result_is_ready)
