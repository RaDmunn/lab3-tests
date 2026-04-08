# OrangeHRM Selenium Pytest Demo

Навчальний проєкт для автоматизації функціонального тестування демо-сайту **OrangeHRM** за допомогою **Python**, **Selenium WebDriver** та **pytest**.

## Мета роботи

Проєкт використовується для двох лабораторних робіт:

- ЛР3: створення автоматизованих UI-тестів для OrangeHRM;
- ЛР4: інтеграція автоматизованого тестування у GitHub Actions.

## Структура проєкту

```text
.
|-- .github
|   `-- workflows
|       `-- test.yml
|-- tests
|   `-- test_orangehrm_login.py
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
|-- README.md
`-- REPORT_TEXT_LR4.md
```

## Що перевіряють тести

1. Успішний вхід у систему.
2. Невдалий вхід із неправильним паролем.
3. Перехід на сторінку Dashboard після авторизації.

## Технології

- Python 3
- Selenium WebDriver
- pytest
- GitHub Actions

## Дані для тестування

- Сайт: `https://opensource-demo.orangehrmlive.com/web/index.php/auth/login`
- Логін: `Admin`
- Пароль: `admin123`

## Локальний запуск

### 1. Створити віртуальне середовище

```powershell
python -m venv .venv
```

### 2. Активувати середовище

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Встановити залежності

```powershell
python -m pip install -r requirements.txt
```

### 4. Запустити тести

```powershell
python -m pytest -v
```

Для headless-режиму:

```powershell
$env:HEADLESS='true'; python -m pytest -v
```

## Налаштування GitHub Actions

Для автоматичного запуску тестів використовується workflow:

- файл: `.github/workflows/test.yml`;
- події запуску: `push`, `pull_request`, `workflow_dispatch`;
- середовище: `ubuntu-latest`;
- Python: `3.11`;
- браузер: стабільний Google Chrome for Testing;
- драйвер: сумісний ChromeDriver, встановлений у workflow;
- запуск тестів: `python -m pytest -v`.

У workflow передаються змінні середовища `HEADLESS=true`, `CHROME_BIN` і `CHROMEDRIVER_BIN`, тому тести працюють у headless-режимі та використовують сумісну пару браузер + драйвер у GitHub Actions.

## Як перевірити CI

1. Завантажити проєкт у GitHub-репозиторій.
2. Додати й закомітити файл `.github/workflows/test.yml`.
3. Виконати `git push`.
4. Відкрити вкладку `Actions` у GitHub.
5. Переконатися, що workflow `Run Selenium Tests` завершився зі статусом `Success`.

## Що потрібно показати у звіті

- сторінку репозиторію GitHub;
- вкладку `Actions` із зеленим успішним workflow;
- лог кроку `Run tests`, де видно запуск `pytest`;
- підсумок виконання тестів.
