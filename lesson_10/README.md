# Lesson 10 — Allure

## Описание проекта

Проект содержит автоматизированные тесты Selenium с использованием паттерна PageObject и библиотеки Allure.

## Используемые технологии

- Python
- Selenium
- Pytest
- Allure Pytest
- Flake8

## Структура проекта

- calculator_page.py — страница калькулятора.
- login_page.py — страница авторизации.
- inventory_page.py — страница каталога товаров.
- cart_page.py — страница корзины.
- checkout_page.py — страница оформления заказа.
- test_calculator.py — тест калькулятора.
- test_saucedemo.py — тест интернет-магазина.
- conftest.py — файл конфигурации Pytest.

## Установка зависимостей

```bash
python -m pip install selenium pytest allure-pytest
```

## Запуск тестов с формированием Allure Results

Из корневой папки проекта выполнить:

```bash
python -m pytest lesson_10 --alluredir=lesson_10/allure-results
```

## Просмотр отчёта Allure

Для просмотра отчёта выполнить:

```bash
allure serve lesson_10/allure-results
```

Для формирования постоянного отчёта:

```bash
allure generate lesson_10/allure-results -o lesson_10/allure-report --clean
```

Для открытия сформированного отчёта:

```bash
allure open lesson_10/allure-report
```

Для работы команд Allure CLI необходимо установить Allure Commandline и Java.

## Проверка стиля кода

```bash
flake8 lesson_10
```

## Важно

Папки allure-results и allure-report не добавляются в Git.
