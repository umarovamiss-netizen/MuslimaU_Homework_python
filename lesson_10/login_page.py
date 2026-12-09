from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    """Класс для работы со страницей авторизации."""

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу авторизации."""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self) -> None:
        """Открывает страницу авторизации."""
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username: str, password: str) -> None:
        """Выполняет вход в систему.

        Args:
            username: Имя пользователя.
            password: Пароль пользователя.
        """
        username_input = self.wait.until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        )
        username_input.send_keys(username)

        password_input = self.driver.find_element(
            *self.PASSWORD_INPUT
        )
        password_input.send_keys(password)

        login_button = self.driver.find_element(
            *self.LOGIN_BUTTON
        )
        login_button.click()
