
import os
from selenium import webdriver
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
import pytest
import allure

@pytest.fixture
def driver():
    browser = os.getenv("BROWSER", "chrome").lower()

    if browser == "chrome":
        options = ChromeOptions()
  #      options.add_argument("--headless")
        driver = webdriver.Chrome(service=ChromeService(), options=options)

    elif browser == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1200")
        options.add_argument("--height=800")
        driver = webdriver.Firefox(service=FirefoxService(), options=options)

    elif browser == "edge":
        options = EdgeOptions()
        options.add_argument("--start-maximized")
        driver = webdriver.Edge(service=EdgeService(), options=options)

    else:
        raise ValueError(f"Navegador No soportado: {browser}")

    yield driver
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()


    if result.when == "call" and result.failed:
        driver = item.funcargs["driver"]
        allure.attach(driver.get_screenshot_as_png(),
                      name="screenshot",
                      attachment_type=allure.attachment_type.PNG)