import pathlib
import datetime

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"
SCREENSHOT_DIR = REPORT_DIR / "screenshots"

REPORT_DIR.mkdir(exist_ok=True)
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture
def browser():
    """共用瀏覽器 fixture:開啟 / 關閉集中管理"""
    options = Options()
    # options.add_argument("--headless=new")
    options.add_argument("--lang=en-US")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """測試失敗時，自動幫忙截圖到 reports/screenshots/"""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("browser")
        if driver is None:
            return

        timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") # 年月日時分秒
        filename = f"{item.name}_{timestamp}.png"
        filepath = SCREENSHOT_DIR / filename

        driver.save_screenshot(str(filepath))
        print(f"\n[SCREENSHOT] Saved to: {filepath}")

        report.screenshot = str(filepath)