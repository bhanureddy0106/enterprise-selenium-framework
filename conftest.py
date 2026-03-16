import pytest
import os
from datetime import datetime
from core.driver_factory import get_driver


@pytest.fixture
def driver():

    driver = get_driver()

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:

        driver = item.funcargs["driver"]

        if not os.path.exists("reports/screenshots"):
            os.makedirs("reports/screenshots")

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        screenshot_name = f"reports/screenshots/failure_{timestamp}.png"

        driver.save_screenshot(screenshot_name)