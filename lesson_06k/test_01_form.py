from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_form():
    driver = webdriver.Edge()

    try:
        driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/data-types.html"
        )

        wait = WebDriverWait(driver, 10)

        fields = {
            "first-name": "Иван",
            "last-name": "Петров",
            "address": "Ленина, 55-3",
            "zip-code": "",
            "city": "Москва",
            "country": "Россия",
            "e-mail": "test@skypro.com",
            "phone": "+7985899998787",
            "job-position": "QA",
            "company": "SkyPro"
        }

        for name, value in fields.items():
            field = wait.until(
                EC.visibility_of_element_located(
                    (By.NAME, name)
                )
            )
            field.send_keys(value)

        driver.find_element(
            By.CSS_SELECTOR, "button[type='submit']"
        ).click()

        wait.until(
            EC.url_contains("data-types-submitted.html")
        )

        assert "data-types-submitted.html" in driver.current_url

        red_field = wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, ".alert-danger")
            )
        )

        assert "alert-danger" in red_field.get_attribute("class")

        green_fields = wait.until(
            lambda d: (
                elements
                if len(elements := d.find_elements(
                    By.CSS_SELECTOR, ".alert-success"
                )) == 9
                else False
            )
        )

        for field in green_fields:
            assert "alert-success" in field.get_attribute("class")

    finally:
        driver.quit()
