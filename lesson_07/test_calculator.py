from selenium import webdriver

from calculator_page import CalculatorPage


def test_calculator():
    driver = webdriver.Chrome()
    page = CalculatorPage(driver)

    try:
        page.open()
        page.set_delay(45)

        page.click_button("7")
        page.click_button("+")
        page.click_button("8")
        page.click_button("=")

        result = page.get_result()

    finally:
        driver.quit()

    assert result == "15"
