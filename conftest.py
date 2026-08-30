# import pytest
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from pages.login_page import LoginPage

# @pytest.fixture(scope="function")
# def driver():
#     service = Service(ChromeDriverManager().install())
#     options = webdriver.ChromeOptions()
#     options.add_argument("--start-maximized")
#     options.add_argument("--disable-notifications")
    
#     driver = webdriver.Chrome(service=service, options=options)
#     yield driver
#     driver.quit()

# @pytest.fixture(scope="function")
# def authenticated_driver(driver):
#     login_page = LoginPage(driver)
#     login_page.login("testingforcoddy15@gmail.com", "Testingcoddy@123")
#     assert login_page.is_dashboard_displayed(), "Login failed! Dashboard not visible."
#     yield driver

#     try:
#         login_page.logout()
#     except Exception:
#         pass
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import LoginPage


@pytest.fixture(scope="module")
def driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()


@pytest.fixture(scope="module")
def authenticated_driver(driver):
    login_page = LoginPage(driver)
    login_page.login("testingforcoddy14@gmail.com", "Testingcoddy@123")
    assert login_page.is_dashboard_displayed(), "Login failed! Dashboard not visible."
    
    yield driver

    # Global logout execution after all module tests finish
    try:
        login_page.logout()
    except Exception:
        pass