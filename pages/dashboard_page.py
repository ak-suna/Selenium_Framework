from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class DashboardPage(BasePage):
    # Sidebar Locators
    CUSTOMERS_LINK = (By.XPATH, "//a[contains(@href, '/clients') or contains(., 'Customers')]")
    PRODUCTS_LINK  = (By.XPATH, "//a[contains(@href, '/products') or contains(., 'Products')]")
    TASKS_LINK     = (By.XPATH, "//a[contains(., 'Tasks & Reminders')]")
    USERS_LINK     = (By.XPATH, "//a[contains(., 'Users')]")
    INVOICES_LINK  = (By.XPATH, "//a[contains(., 'Invoices')]")

    def __init__(self, driver):
        super().__init__(driver)

    def go_to_customers(self):
        self.click(self.CUSTOMERS_LINK)
        # We will import and return CustomersPage(self.driver) here next