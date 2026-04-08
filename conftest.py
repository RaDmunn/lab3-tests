import json
import os
import subprocess
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.selenium_manager import SeleniumManager


PROJECT_ROOT = Path(__file__).resolve().parent
SELENIUM_CACHE_DIR = PROJECT_ROOT / ".selenium"
CHROME_PATHS = (
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
)


def get_chrome_path():
    for path in CHROME_PATHS:
        if path.exists():
            return path

    raise FileNotFoundError(
        "Google Chrome was not found. Install Chrome or update CHROME_PATHS in conftest.py."
    )


def get_chromedriver_path(browser_path):
    SELENIUM_CACHE_DIR.mkdir(exist_ok=True)
    manager_binary = SeleniumManager._get_binary()
    command = [
        str(manager_binary),
        "--browser",
        "chrome",
        "--browser-path",
        str(browser_path),
        "--cache-path",
        str(SELENIUM_CACHE_DIR),
        "--language-binding",
        "python",
        "--output",
        "json",
    ]

    creationflags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    completed = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True,
        encoding="utf-8",
        creationflags=creationflags,
    )
    result = json.loads(completed.stdout)
    return result["result"]["driver_path"]


@pytest.fixture
def driver():
    options = Options()
    browser_path = get_chrome_path()

    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")

    options.add_argument("--lang=en-US")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-background-networking")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-features=Translate")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("prefs", {"intl.accept_languages": "en,en_US"})
    options.binary_location = str(browser_path)

    service = Service(executable_path=get_chromedriver_path(browser_path))
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()
