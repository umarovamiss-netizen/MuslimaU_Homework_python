from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_shop():
    driver = webdriver.Firefox()

    try:
        wait = WebDriverWait(driver, 10)

        driver.get("https://www.saucedemo.com/")

        wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        ).send_keys("standard_user")

        driver.find_element(By.ID, "password").send_keys(
            "secret_sauce"
        )

        driver.find_element(By.ID, "login-button").click()

        products = [
            "add-to-cart-sauce-labs-backpack",
            "add-to-cart-sauce-labs-bolt-t-shirt",
            "add-to-cart-sauce-labs-onesie"
        ]

        for product in products:
            wait.until(
                EC.element_to_be_clickable((By.ID, product))
            ).click()

        driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()

        wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()

        driver.find_element(By.ID, "first-name").send_keys(
            "Муслима"
        )
        driver.find_element(By.ID, "last-name").send_keys(
            "Умарова"
        )
        driver.find_element(By.ID, "postal-code").send_keys(
            "628447"
        )

        driver.find_element(By.ID, "continue").click()

        total = wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "summary_total_label")
            )
        ).text

        assert total == "Total: $58.29"

    finally:
        driver.quit()
