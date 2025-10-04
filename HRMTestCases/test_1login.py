import time

import pytest
from Pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Data-driven test data: (username, password, expected_result)
test_data = [
    ("", "", False),
    ("Admin", "wrongpass", False),
    ("wronguser", "admin123", False),
    ("Admin", "admin123", True),
]

@pytest.mark.usefixtures("open_browser")
@pytest.mark.order(1)
class TestLogin:


    @pytest.mark.parametrize("username,password,expected", test_data)
    def test_login(self, open_browser, username, password, expected):
        login_page = LoginPage(open_browser)
        login_page.login(username,password)

        wait = WebDriverWait(open_browser, 10)

        if expected:
            time.sleep(2)
            try:
                # Assert dashboard visible
                dashboard_header = wait.until(
                    EC.presence_of_element_located((By.XPATH, "//h6[text()='Dashboard']"))
                )
                assert dashboard_header.is_displayed(), f"❌ Dashboard not displayed for user {username}"
                wait.until(EC.url_contains("dashboard"))
                print(f"✅ Login passed for valid user: {username}")
            except Exception:
                pytest.fail("❌ Login failed for valid credentials", pytrace=True)
        else:
            time.sleep(2)
            try:
                # Assert error message visible
                error_message = wait.until(
                    EC.presence_of_element_located((By.XPATH, "//p[contains(@class,'oxd-alert-content-text')]"))
                )
                assert error_message.is_displayed(), "❌ Error message not displayed for invalid login"
                print(f"✅ Correct error displayed for invalid login: {username}/{password}")
            except Exception:
                pytest.fail("❌ Error message not displayed for invalid login", pytrace=True)

