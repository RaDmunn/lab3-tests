# OrangeHRM Selenium Pytest Demo

Навчальний проєкт для автоматизації функціонального тестування демо-сайту **OrangeHRM** за допомогою **Python**, **Selenium WebDriver** та **pytest**.

## Мета роботи

Реалізувати базові автоматизовані тести для перевірки авторизації у вебзастосунку:

- успішний вхід у систему;
- невдалий вхід із неправильним паролем;
- перевірка переходу на сторінку Dashboard після входу.

## Структура проєкту

```text
.
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
|-- README.md
|-- REPORT_TEXT.md
`-- tests
    `-- test_orangehrm_login.py
```

## Технології

- Python 3
- Selenium WebDriver
- pytest

## Сайт для тестування

- URL: `https://opensource-demo.orangehrmlive.com/web/index.php/auth/login`
- Логін: `Admin`
- Пароль: `admin123`

## Опис тестів

### 1. Successful login

Тест відкриває сторінку входу, вводить коректні облікові дані та перевіряє:

- що після входу відкривається URL сторінки Dashboard;
- що у верхній панелі відображається ім'я користувача.

### 2. Login with invalid password

Тест вводить правильний логін і неправильний пароль та перевіряє:

- що на сторінці з'являється повідомлення `Invalid credentials`;
- що користувач залишається на сторінці входу.

### 3. Redirect to dashboard after login

Тест виконує вхід і перевіряє:

- що відкрилася точна адреса сторінки Dashboard;
- що пункт меню Dashboard активний і сторінка успішно відображена.

## Як запустити проєкт

### 1. Створити віртуальне середовище

```bash
python -m venv .venv
```

### 2. Активувати віртуальне середовище

Для Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

Для Windows CMD:

```bash
.venv\Scripts\activate.bat
```

### 3. Встановити залежності

```bash
python -m pip install -r requirements.txt
```

### 4. Запустити тести

```bash
python -m pytest
```

Або у більш детальному режимі:

```bash
python -m pytest -v
```

## Додатково

- У проєкті використані **явні очікування** через `WebDriverWait`.
- Для запуску потрібен встановлений браузер **Google Chrome**.
- Selenium Manager автоматично підбере відповідний драйвер для браузера.

## Очікуваний результат

Після запуску `pytest` у терміналі має відобразитися інформація про виконання трьох тестів та їхній статус: `PASSED` або `FAILED`.
