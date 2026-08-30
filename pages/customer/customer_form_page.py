# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select, WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from pages.base_page import BasePage


# class CustomerFormPage(BasePage):
#     # ==========================================
#     # LOCATORS
#     # ==========================================
#     # Page Headers
#     NEW_CUSTOMER_HEADER  = (By.XPATH, "//h1[normalize-space()='New customer']")
#     EDIT_CUSTOMER_HEADER = (By.XPATH, "//h1[normalize-space()='Edit customer']")

#     # Buttons
#     CREATE_CUSTOMER_BTN = (By.XPATH, "//button[@form='customer-form' and contains(., 'Create customer')]")
#     SAVE_CHANGES_BTN    = (By.XPATH, "//button[@form='customer-form' and contains(., 'Save changes')]")

#     # Organization Section
#     CUSTOMER_NAME_INPUT = (By.NAME, "customer_name")
#     TAX_ID_INPUT        = (By.NAME, "tax_id")
#     GROUP_DROPDOWN      = (By.NAME, "customer_group")

#     # Primary Contact Section
#     CONTACT_NAME_INPUT  = (By.NAME, "contact_name")
#     EMAIL_INPUT         = (By.NAME, "email_id")
#     MOBILE_INPUT        = (By.NAME, "mobile_no")
#     COMPANY_PHONE_INPUT = (By.NAME, "company_phone")

#     # Billing Address Section
#     ADDRESS_LINE1_INPUT = (By.NAME, "address_line1")
#     PROVINCE_DROPDOWN   = (By.XPATH, "//select[option[normalize-space()='Select province']]")
#     DISTRICT_DROPDOWN   = (By.XPATH, "//select[option[normalize-space()='Select district']]")

#     def __init__(self, driver):
#         super().__init__(driver)

#     # ==========================================
#     # ACTION METHODS
#     # ==========================================
#     def fill_organization_details(self, name, group=None, tax_id=None):
#         """Fills out the Organization card fields."""
#         self.send_keys(self.CUSTOMER_NAME_INPUT, name)
        
#         if group:
#             dropdown = WebDriverWait(self.driver, 10).until(
#                 EC.presence_of_element_located(self.GROUP_DROPDOWN)
#             )
#             Select(dropdown).select_by_visible_text(group)
            
#         if tax_id:
#             self.send_keys(self.TAX_ID_INPUT, tax_id)

#     def fill_primary_contact(self, contact_name=None, email=None, mobile=None, phone=None):
#         """Fills out the Primary Contact card fields."""
#         if contact_name:
#             self.send_keys(self.CONTACT_NAME_INPUT, contact_name)
#         if email:
#             self.send_keys(self.EMAIL_INPUT, email)
#         if mobile:
#             self.send_keys(self.MOBILE_INPUT, mobile)
#         if phone:
#             self.send_keys(self.COMPANY_PHONE_INPUT, phone)

#     def fill_billing_address(self, address=None, province=None, district=None):
#         """Fills out Billing Address and dependent dropdowns."""
#         if address:
#             self.send_keys(self.ADDRESS_LINE1_INPUT, address)
            
#         if province:
#             province_el = WebDriverWait(self.driver, 10).until(
#                 EC.presence_of_element_located(self.PROVINCE_DROPDOWN)
#             )
#             Select(province_el).select_by_visible_text(province)

#         if district:
#             # Wait for dynamic district dropdown to enable after selecting province
#             district_el = WebDriverWait(self.driver, 10).until(
#                 EC.element_to_be_clickable(self.DISTRICT_DROPDOWN)
#             )
#             Select(district_el).select_by_visible_text(district)

#     def submit_create(self):
#         """Clicks Create Customer button."""
#         self.click(self.CREATE_CUSTOMER_BTN)

#     def submit_save(self):
#         """Clicks Save Changes button when editing."""
#         self.click(self.SAVE_CHANGES_BTN)
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CustomerFormPage(BasePage):
    # ==========================================
    # LOCATORS
    # ==========================================
    NEW_CUSTOMER_HEADER  = (By.XPATH, "//h1[normalize-space()='New customer']")
    EDIT_CUSTOMER_HEADER = (By.XPATH, "//h1[normalize-space()='Edit customer']")

    # Buttons
    CREATE_CUSTOMER_BTN = (By.XPATH, "//button[@form='customer-form' and contains(., 'Create customer')]")
    SAVE_CHANGES_BTN    = (By.XPATH, "//button[@form='customer-form' and contains(., 'Save changes')]")

    # Organization Section
    CUSTOMER_NAME_INPUT = (By.NAME, "customer_name")
    TAX_ID_INPUT        = (By.NAME, "tax_id")
    GROUP_DROPDOWN      = (By.NAME, "customer_group")

    # Primary Contact Section
    CONTACT_NAME_INPUT  = (By.NAME, "contact_name")
    EMAIL_INPUT         = (By.NAME, "email_id")
    MOBILE_INPUT        = (By.NAME, "mobile_no")
    COMPANY_PHONE_INPUT = (By.NAME, "company_phone")

    # Billing Address Section
    ADDRESS_LINE1_INPUT = (By.NAME, "address_line1")
    PROVINCE_DROPDOWN   = (By.XPATH, "//select[option[normalize-space()='Select province']]")
    DISTRICT_DROPDOWN   = (By.XPATH, "//select[option[normalize-space()='Select district']]")

    def __init__(self, driver):
        super().__init__(driver)

    # ==========================================
    # ACTION METHODS
    # ==========================================
    def fill_organization_details(self, name, group=None, tax_id=None):
        """Fills Organization fields."""
        self.send_keys(self.CUSTOMER_NAME_INPUT, name)

        if group:
            dropdown = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.GROUP_DROPDOWN)
            )
            Select(dropdown).select_by_visible_text(group)

        if tax_id:
            self.send_keys(self.TAX_ID_INPUT, tax_id)

    def fill_primary_contact(self, contact_name=None, email=None, mobile=None, phone=None):
        """Fills Primary Contact fields."""
        if contact_name:
            self.send_keys(self.CONTACT_NAME_INPUT, contact_name)
        if email:
            self.send_keys(self.EMAIL_INPUT, email)
        if mobile:
            self.send_keys(self.MOBILE_INPUT, mobile)
        if phone:
            self.send_keys(self.COMPANY_PHONE_INPUT, phone)

    def fill_billing_address(self, address=None, province=None, district=None):
        """Fills Billing Address and dependent dropdowns."""
        if address:
            self.send_keys(self.ADDRESS_LINE1_INPUT, address)

        if province:
            province_el = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.PROVINCE_DROPDOWN)
            )
            Select(province_el).select_by_visible_text(province)

        if district:
            district_el = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(self.DISTRICT_DROPDOWN)
            )
            Select(district_el).select_by_visible_text(district)

    def submit_create(self):
        self.click(self.CREATE_CUSTOMER_BTN)

    def submit_save(self):
        self.click(self.SAVE_CHANGES_BTN)