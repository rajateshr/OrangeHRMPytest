import pytest
from selenium import webdriver
from pathlib import Path
from datetime import datetime
import base64

# Services
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from Pages.login_page import LoginPage

BASE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"


# ------------------- Command Line Option -------------------
def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome,firefox",
        help="Comma-separated browser list: chrome,firefox",
    )

# ------------------- Browser Setup Fixture -------------------
@pytest.fixture(scope="class")
def setup_browser(request):
    """Fixture that reads browser(s) from CLI and creates driver instance."""

    # Parse the CLI argument
    browsers = request.config.getoption("--browser").split(",")
    browser_name = request.param if hasattr(request, "param") else browsers[0]
    browser_name = browser_name.strip().lower()

    if browser_name == "chrome":
        options = ChromeOptions()
        # options.add_argument("--headless")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)

    elif browser_name == "firefox":
        options = FirefoxOptions()
        # options.headless = True
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)

    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get(BASE_URL)
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    request.cls.driver = driver
    yield driver
    print(f"\n[TearDown] Closing {browser_name} browser...")
    driver.quit()
# ------------------- pytest-html Hooks -------------------
@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    """Setup custom report path"""
    today = datetime.now()
    report_dir = Path("reports", today.strftime("%Y%m%d"))
    report_dir.mkdir(parents=True, exist_ok=True)

    report_file = report_dir / f"HRM_Report_{today.strftime('%Y%m%d%H%M')}.html"
    config.option.htmlpath = str(report_file)
    config.option.self_contained_html = True


def pytest_html_report_title(report):
    report.title = "OrangeHRM Automation Report"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach screenshot to report on failure."""
    outcome = yield
    report = outcome.get_result()

    # Run only for actual test call failures (not setup/teardown)
    if report.when == "call" and report.failed:
        driver = None

        # Try to get driver from the test class or fixture
        if hasattr(item, "instance"):
            driver = getattr(item.instance, "driver", None)
        if driver is None:
            # fallback: check if driver exists in fixture request
            driver = item.funcargs.get("setup_browser", None)
            driver = item.funcargs.get("open_browser", None)

        if driver:
            report_dir = Path(item.config.option.htmlpath).parent
            screenshots_dir = report_dir / "screenshots"
            screenshots_dir.mkdir(parents=True, exist_ok=True)

            file_name = f"{item.name}_{datetime.now().strftime('%Y%m%d%H%M%S')}.png"
            screenshot_path = screenshots_dir / file_name
            driver.save_screenshot(str(screenshot_path))

            # Attach to pytest-html
            if item.config.pluginmanager.has_plugin("html"):
                from pytest_html import extras
                report.extra = getattr(report, "extra", [])

                # Inline image (base64)
                with open(screenshot_path, "rb") as f:
                    encoded_img = base64.b64encode(f.read()).decode("utf-8")
                report.extra.append(extras.image(
                    f"data:image/png;base64,{encoded_img}",
                    mime_type="image/png",
                ))

                # Add clickable file link
                report.extra.append(extras.url(f"file://{screenshot_path.resolve()}", name="Open Screenshot"))

@pytest.fixture(scope="session")
def open_browser(request):
    # Parse the CLI argument
    browsers = request.config.getoption("--browser").split(",")
    browser_name = request.param if hasattr(request, "param") else browsers[0]
    browser_name = browser_name.strip().lower()



    if browser_name.lower() == "chrome":
        #chrome_options = ChromeOptions()
        #chrome_options.add_argument("--headless")  # headless mode
        #chrome_options.add_argument("--window-size=1920,1080")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
    elif browser_name.lower() == "firefox":
        #firefox_options = FirefoxOptions()
        #firefox_options.headless = True  # headless mode
        #firefox_options.add_argument("--width=1920")
        #firefox_options.add_argument("--height=1080")
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service)
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get(BASE_URL)

    yield driver

    print("\n[TearDown] Closing browser (session)...")
    driver.quit()