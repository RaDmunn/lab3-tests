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
    chrome_bin = os.getenv("CHROME_BIN")
    if chrome_bin:
        chrome_path = Path(chrome_bin)
        if chrome_path.exists():
            return chrome_path

    for path in CHROME_PATHS:
        if path.exists():
            return path

    if os.name == "nt":
        raise FileNotFoundError(
            "Google Chrome was not found. Install Chrome or set CHROME_BIN in the environment."
        )

    return None


def get_chromedriver_path(browser_path):
    chromedriver_bin = os.getenv("CHROMEDRIVER_BIN")
    if chromedriver_bin:
        chromedriver_path = Path(chromedriver_bin)
        if chromedriver_path.exists():
            return str(chromedriver_path)

    SELENIUM_CACHE_DIR.mkdir(exist_ok=True)
    manager_binary = SeleniumManager._get_binary()
    command = [
        str(manager_binary),
        "--browser",
        "chrome",
        "--cache-path",
        str(SELENIUM_CACHE_DIR),
        "--language-binding",
        "python",
        "--output",
        "json",
    ]

    if browser_path is not None:
        command.extend(["--browser-path", str(browser_path)])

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
    headless_enabled = os.getenv("HEADLESS", "false").lower() == "true"

    if headless_enabled:
        options.add_argument("--headless=new")

    options.add_argument("--lang=en-US")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-features=Translate")
    options.add_argument("--disable-background-networking")
    options.add_argument("--disable-notifications")
    options.add_experimental_option("prefs", {"intl.accept_languages": "en,en_US"})
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    if headless_enabled or os.name != "nt":
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    if browser_path is not None:
        options.binary_location = str(browser_path)

    service = Service(executable_path=get_chromedriver_path(browser_path))
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()
