# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage

# class LoginPage(BasePage):
#     # Locators
#     USERNAME_INPUT = (By.ID, "username")
#     PASSWORD_INPUT = (By.ID, "password")
#     SIGNIN_BTN     = (By.XPATH, "//button[contains(text(),'Sign in')]")
#     DASHBOARD_TEXT = (By.XPATH, "//span[contains(text(),'Dashboard')] | //h2[contains(text(),'Dashboard')]")
#     PROFILE_ICON   = (By.ID, "profile")
#     LOGOUT_BTN     = (By.CLASS_NAME, "lni-exit")

#     def __init__(self, driver):
#         super().__init__(driver)
#         self.url = "https://demo.coddypro.com/login"

#     def navigate(self):
#         self.driver.get(self.url)

#     def login(self, username, password):
#         self.navigate()
#         self.type_text(self.USERNAME_INPUT, username)
#         self.type_text(self.PASSWORD_INPUT, password)
#         self.click(self.SIGNIN_BTN)

#     def is_dashboard_displayed(self):
#         return self.is_element_visible(self.DASHBOARD_TEXT)

#     def logout(self):
#         if self.is_element_visible(self.PROFILE_ICON):
#             self.click(self.PROFILE_ICON)
#             self.click(self.LOGOUT_BTN)
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.dashboard_page import DashboardPage

class LoginPage(BasePage):
    USERNAME_INPUT       = (By.ID, "username")
    PASSWORD_INPUT       = (By.ID, "password")
    SIGNIN_BTN           = (By.XPATH, "//button[contains(text(),'Sign in')]")
    DASHBOARD_TEXT       = (By.XPATH, "//span[contains(., 'Dashboard')] | //h2[contains(., 'Dashboard')]")
    SIGN_OUT_BTN         = (By.XPATH, "//button[@aria-label='Sign out']")
    
    # Logout Locators
    SIDEBAR_SIGNOUT_BTN  = (By.XPATH, "//button[@aria-label='Sign out']")
    MODAL_SIGNOUT_BTN    = (By.XPATH, "//button[contains(@class,'bg-red-600') and contains(text(),'Sign out')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://demo.coddypro.com/login"

    def navigate(self):
        self.driver.get(self.url)

    def login(self, username, password):
        self.navigate()
        self.send_keys(self.USERNAME_INPUT, username)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click(self.SIGNIN_BTN)
        return DashboardPage(self.driver)

    def is_dashboard_displayed(self):
        return (
            "dashboard" in self.driver.current_url.lower()
            or self.is_element_visible(self.SIGN_OUT_BTN)
            or self.is_element_visible(self.DASHBOARD_TEXT)
        )

    def logout(self):
        # 1. Click sidebar sign out button
        self.click(self.SIDEBAR_SIGNOUT_BTN)
        # 2. Click red confirmation sign out button in modal
        self.click(self.MODAL_SIGNOUT_BTN)