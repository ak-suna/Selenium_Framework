from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CustomerDetailsPage:
    def __init__(self, driver):
        self.driver = driver

    # Locators
    CUSTOMER_HEADER = (By.XPATH, "//*[contains(text(), 'Acme Testing Corp Updated')]")
    
    # Action Buttons (case-resilient matches)
    VIEW_LEDGER_BTN = (By.XPATH, "//*[contains(text(), 'View ledger')]")
    EDIT_CUSTOMER_BTN = (By.XPATH, "//*[contains(text(), 'Edit customer')]")
    NEW_INVOICE_BTN = (By.XPATH, "//*[contains(text(), 'Invoice')]")
    
    # Card Containers
    CONTACT_DETAILS_CARD = (By.XPATH, "//*[contains(text(), 'Contact details')]")
    BILLING_IDENTITY_CARD = (By.XPATH, "//*[contains(text(), 'Billing identity')]")
    RECENT_INVOICES_CARD = (By.XPATH, "//*[contains(text(), 'Recent invoices')]")

    def is_details_page_loaded(self, customer_name="Acme Testing Corp Updated"):
        """Checks if URL path and customer heading match expected values."""
        WebDriverWait(self.driver, 10).until(
            EC.url_contains("clients/detail")
        )
        heading_locator = (By.XPATH, f"//*[contains(text(), '{customer_name}')]")
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(heading_locator)
        ).is_displayed()

    def is_element_visible(self, locator):
        try:
            return WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(locator)
            ).is_displayed()
        except Exception:
            return False