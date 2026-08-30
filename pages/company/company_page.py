# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage


# class CompanyPage(BasePage):
#     def __init__(self, driver):
#         super().__init__(driver)
#         self.url = "http://demo.coddypro.com/company"

#     # Header & Core Controls
#     PAGE_HEADER = (By.XPATH, "//h1[contains(text(), 'Company Profile')]")
#     REFRESH_BTN = (By.XPATH, "//button[contains(@class, 'h-9 w-9')]")

#     # Core Details Fields
#     COMPANY_NAME_INPUT = (By.XPATH, "//label[contains(text(),'Company Name')]/following-sibling::input | //input[@value='Demo Private Limited']")
#     ABBREVIATION_INPUT = (By.XPATH, "//input[@maxlength='5']")
#     SAVE_COMPANY_BTN = (By.XPATH, "//button[contains(text(), 'Save Company Details')]")

#     # Billing Address Fields
#     ADDRESS_TITLE_INPUT = (By.XPATH, "//input[@placeholder='Head Office']")
#     ADDRESS_LINE1_INPUT = (By.XPATH, "//input[@placeholder='Street, building, area']")
#     PROVINCE_DROPDOWN = (By.XPATH, "//select[option[contains(text(),'Select province')]]")
#     SAVE_BILLING_BTN = (By.XPATH, "//button[contains(., 'Save billing address')]")

#     # Branch Management
#     ADD_BRANCH_BTN = (By.XPATH, "//button[contains(., 'Add Branch')]")
#     CANCEL_BRANCH_BTN = (By.XPATH, "//button[contains(., 'Cancel')]")
#     BRANCH_TITLE_INPUT = (By.XPATH, "//input[@placeholder='e.g. Kathmandu Head Office']")
#     BRANCH_ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='Street address']")
#     SAVE_BRANCH_BTN = (By.XPATH, "//button[contains(text(), 'Save Branch')]")

#     def open_company_page(self):
#         """Navigates to the company profile page."""
#         self.driver.get(self.url)

#     def click_add_branch(self):
#         """Clicks the Add Branch button with slow_mo delay."""
#         self.click(self.ADD_BRANCH_BTN)

#     def click_cancel_branch(self):
#         """Clicks the Cancel button inside the branch form with slow_mo delay."""
#         self.click(self.CANCEL_BRANCH_BTN)

#     def is_branch_form_visible(self):
#         """Checks if the branch title input appears after clicking Add Branch."""
#         return self.is_element_visible(self.BRANCH_TITLE_INPUT)
import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CompanyPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "http://demo.coddypro.com/company"

    # Header
    PAGE_HEADER = (By.XPATH, "//h1[text()='Company Profile']")

    # --- 1. CORE DETAILS & CONTACT ---
    COMPANY_NAME_INPUT = (By.XPATH, "//div[label[text()='Company Name']]/input")
    ABBREVIATION_INPUT = (By.XPATH, "//div[label[text()='Abbreviation']]/input | //input[@maxlength='5']")
    TAX_ID_INPUT = (By.XPATH, "//div[label[contains(text(),'Tax ID')]]/input")
    DOMAIN_INPUT = (By.XPATH, "//div[label[contains(text(),'Domain')]]/input")
    EMAIL_INPUT = (By.XPATH, "//div[label[text()='Email']]/input")
    PHONE_INPUT = (By.XPATH, "//div[label[text()='Phone No']]/input")
    WEBSITE_INPUT = (By.XPATH, "//div[label[text()='Website']]/input")
    
    # Custom Triggers
    COUNTRY_DROPDOWN_BTN = (By.XPATH, "(//div[label[normalize-space()='Country']]//button[@aria-haspopup='listbox' or @role='combobox'])[1]")
    DEFAULT_CURRENCY_INPUT = (By.XPATH, "//div[label[contains(text(),'Default Currency')]]/input")
    SAVE_COMPANY_BTN = (By.XPATH, "//button[@type='submit' and contains(text(),'Save Company Details')]")

    # --- 2. INVOICE / BILLING ADDRESS ---
    BILLING_TITLE_INPUT = (By.XPATH, "//div[label[text()='Address title']]/input")
    BILLING_LINE1_INPUT = (By.XPATH, "//div[label[text()='Address line 1']]/input")
    BILLING_LINE2_INPUT = (By.XPATH, "//div[label[text()='Address line 2']]/input")
    POSTAL_CODE_INPUT = (By.XPATH, "//div[label[text()='Postal code']]/input")
    BILLING_COUNTRY_DROPDOWN_BTN = (By.XPATH, "(//div[label[normalize-space()='Country']]//button[@aria-haspopup='listbox' or @role='combobox'])[last()]")
    
    # Province and District are native HTML select inputs.
    PROVINCE_DROPDOWN = (By.XPATH, "//div[label[text()='Province']]//select")
    DISTRICT_DROPDOWN = (By.XPATH, "//div[label[text()='District']]//select")
    
    BILLING_PHONE_INPUT = (By.XPATH, "//div[label[text()='Billing phone']]/input")
    BILLING_EMAIL_INPUT = (By.XPATH, "//div[label[text()='Billing email']]/input")
    SAVE_BILLING_BTN = (By.XPATH, "//button[@type='submit' and contains(.,'Save billing address')]")

    # --- 3. COMPANY BRANCHES (Scoped strictly within //form) ---
    ADD_BRANCH_BTN = (By.XPATH, "//button[contains(.,'Add Branch')]")
    BRANCH_TITLE_INPUT = (By.XPATH, "//form[.//button[@type='submit' and contains(.,'Save Branch')]]//div[label[normalize-space()='Branch Title']]//input")
    BRANCH_TYPE_INPUT = (By.XPATH, "//form[.//button[@type='submit' and contains(.,'Save Branch')]]//div[label[normalize-space()='Type']]//input")
    BRANCH_COUNTRY_DROPDOWN_BTN = (By.XPATH, "//form[.//button[@type='submit' and contains(.,'Save Branch')]]//div[label[normalize-space()='Country']]//button[@aria-haspopup='listbox' or @role='combobox']")
    BRANCH_ADDRESS_LINE1 = (By.XPATH, "//form[.//button[@type='submit' and contains(.,'Save Branch')]]//div[label[normalize-space()='Address Line 1']]//input")
    BRANCH_CITY_INPUT = (By.XPATH, "//form[.//button[@type='submit' and contains(.,'Save Branch')]]//div[label[normalize-space()='City']]//input")
    BRANCH_STATE_INPUT = (By.XPATH, "//form[.//button[@type='submit' and contains(.,'Save Branch')]]//div[label[normalize-space()='State']]//input")
    BRANCH_PHONE_INPUT = (By.XPATH, "//form[.//button[@type='submit' and contains(.,'Save Branch')]]//div[label[normalize-space()='Phone']]//input")
    BRANCH_EMAIL_INPUT = (By.XPATH, "//form[.//button[@type='submit' and contains(.,'Save Branch')]]//div[label[normalize-space()='Email']]//input[@type='email' or @type='text' or not(@type)]")
    SAVE_BRANCH_BTN = (By.XPATH, "//form[.//button[@type='submit' and contains(.,'Save Branch')]]//button[@type='submit' and contains(text(),'Save Branch')]")

    def open_company_page(self):
        self.driver.get(self.url)

    def fill_and_save_core_details(self, name, abbrev, tax_id="", domain="", email="", phone="", website="", country="", currency=""):
        self.send_keys(self.COMPANY_NAME_INPUT, name)
        self.send_keys(self.ABBREVIATION_INPUT, abbrev)
        if tax_id: self.send_keys(self.TAX_ID_INPUT, tax_id)
        if domain: self.send_keys(self.DOMAIN_INPUT, domain)
        if email: self.send_keys(self.EMAIL_INPUT, email)
        if phone: self.send_keys(self.PHONE_INPUT, phone)
        if website: self.send_keys(self.WEBSITE_INPUT, website)
        if currency: self.send_keys(self.DEFAULT_CURRENCY_INPUT, currency)
        
        if country:
            self.select_custom_dropdown(self.COUNTRY_DROPDOWN_BTN, country)

        self.click(self.SAVE_COMPANY_BTN)
        time.sleep(1.5)  # Wait for save toast to disappear

    def fill_and_save_billing_address(self, title, line1, line2="", postal="", country="", province="", district="", phone="", email=""):
        self.send_keys(self.BILLING_TITLE_INPUT, title)
        self.send_keys(self.BILLING_LINE1_INPUT, line1)
        if line2: self.send_keys(self.BILLING_LINE2_INPUT, line2)
        if postal: self.send_keys(self.POSTAL_CODE_INPUT, postal)

        if country:
            self.select_custom_dropdown(self.BILLING_COUNTRY_DROPDOWN_BTN, country)

        if province:
            self.select_native_dropdown(self.PROVINCE_DROPDOWN, province)

        if district:
            self.select_native_dropdown(self.DISTRICT_DROPDOWN, district)

        if phone: self.send_keys(self.BILLING_PHONE_INPUT, phone)
        if email: self.send_keys(self.BILLING_EMAIL_INPUT, email)

        self.click(self.SAVE_BILLING_BTN)
        time.sleep(1.5)  # Wait for save toast to disappear

    def fill_and_save_branch(self, title, address, city, branch_type="Office", country="", state="", phone="", email=""):
        self.send_keys(self.BRANCH_TITLE_INPUT, title)
        if branch_type:
            self.send_keys(self.BRANCH_TYPE_INPUT, branch_type)

        if country:
            self.select_custom_dropdown(self.BRANCH_COUNTRY_DROPDOWN_BTN, country)

        self.send_keys(self.BRANCH_ADDRESS_LINE1, address)
        self.send_keys(self.BRANCH_CITY_INPUT, city)
        if state: self.send_keys(self.BRANCH_STATE_INPUT, state)
        if phone: self.send_keys(self.BRANCH_PHONE_INPUT, phone)
        if email: self.send_keys(self.BRANCH_EMAIL_INPUT, email)
        self.click(self.SAVE_BRANCH_BTN)
        time.sleep(1.0)

    def is_branch_in_table(self, branch_title):
        branch_cell = (By.XPATH, f"//table//td[contains(text(),'{branch_title}')]")
        try:
            self.wait.until(lambda d: self.is_element_visible(branch_cell))
            return True
        except Exception:
            return False