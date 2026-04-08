from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


LOGIN_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
VALID_USERNAME = "Admin"
VALID_PASSWORD = "admin123"
INVALID_PASSWORD = "wrong_password_123"
DASHBOARD_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index"
WAIT_TIMEOUT = 15


USER_DROPDOWN_NAME = (By.CSS_SELECTOR, ".oxd-userdropdown-name")
LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
ERROR_MESSAGE = (By.CSS_SELECTOR, ".oxd-alert-content-text")
ACTIVE_DASHBOARD_MENU_ITEM = (
    By.CSS_SELECTOR,
    ".oxd-main-menu-item.active[href$='/dashboard/index']",
)
TOPBAR_BREADCRUMB = (By.CSS_SELECTOR, ".oxd-topbar-header-breadcrumb")


def open_login_page(driver):
    driver.get(LOGIN_URL)
    return WebDriverWait(driver, WAIT_TIMEOUT)


def login(driver, wait, username, password):
    username_input = wait.until(EC.visibility_of_element_located((By.NAME, "username")))
    password_input = wait.until(EC.visibility_of_element_located((By.NAME, "password")))
    login_button = wait.until(EC.element_to_be_clickable(LOGIN_BUTTON))

    username_input.clear()
    username_input.send_keys(username)
    password_input.clear()
    password_input.send_keys(password)
    login_button.click()


def wait_for_dashboard_page(wait):
    wait.until(EC.url_to_be(DASHBOARD_URL))
    return wait.until(EC.visibility_of_element_located(ACTIVE_DASHBOARD_MENU_ITEM))


def test_successful_login(driver):
    wait = open_login_page(driver)

    login(driver, wait, VALID_USERNAME, VALID_PASSWORD)

    active_dashboard_link = wait_for_dashboard_page(wait)
    user_dropdown = wait.until(EC.visibility_of_element_located(USER_DROPDOWN_NAME))

    assert driver.current_url == DASHBOARD_URL
    assert active_dashboard_link.get_attribute("href") == DASHBOARD_URL
    assert user_dropdown.text.strip() != ""


def test_login_with_invalid_password(driver):
    wait = open_login_page(driver)

    login(driver, wait, VALID_USERNAME, INVALID_PASSWORD)

    error_message = wait.until(EC.visibility_of_element_located(ERROR_MESSAGE))

    assert "Invalid credentials" in error_message.text
    assert "/auth/login" in driver.current_url


def test_redirect_to_dashboard_after_login(driver):
    wait = open_login_page(driver)

    login(driver, wait, VALID_USERNAME, VALID_PASSWORD)

    active_dashboard_link = wait_for_dashboard_page(wait)
    breadcrumb = wait.until(EC.visibility_of_element_located(TOPBAR_BREADCRUMB))

    assert driver.current_url == DASHBOARD_URL
    assert active_dashboard_link.get_attribute("href") == DASHBOARD_URL
    assert breadcrumb.is_displayed()
