from selenium import webdriver


def test_session_storage_auth():
    driver = webdriver.Chrome()

    try:
        driver.get("https://gitflic.ru/")

        # Cookie первого пользователя
        cookie_user1 = {
            "name": "Session",
            "value": "YTUxN2NjNmItNDI2Zi00NDBhLWE2YWQtMWRmYWUzOWY3YjFl",
            "domain": "gitflic.ru",
            "path": "/"
        }

        driver.add_cookie(cookie_user1)
        driver.refresh()

        driver.get("https://gitflic.ru/user/umimu2708")
        url_user1 = driver.current_url

        # Выход из первого аккаунта
        driver.delete_all_cookies()

        driver.get("https://gitflic.ru/")

        # Cookie второго пользователя
        cookie_user2 = {
            "name": "Session",
            "value": "ZjIzOGE0MzAtN2JkOC00ZmI3LTgyYzItM2QyYjNmNjZkNTA4",
            "domain": "gitflic.ru",
            "path": "/"
        }

        driver.add_cookie(cookie_user2)
        driver.refresh()

        driver.get("https://gitflic.ru/user/muslum_98")
        url_user2 = driver.current_url

        assert url_user1 != url_user2

    finally:
        driver.quit()
