# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select, WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from pages.base_page import BasePage

# class CustomersPage(BasePage):
#     # ==========================================
#     # LOCATORS
#     # ==========================================
#     SIDEBAR_CUSTOMERS_LINK = (By.XPATH, "//a[@title='Customers' or contains(@href, '/clients')]")
    
#     ADD_CUSTOMER_BTN   = (By.XPATH, "//button[contains(., 'Add customer')]")
#     SEARCH_INPUT       = (By.XPATH, "//input[contains(@placeholder, 'Search customers')]")
#     GROUP_DROPDOWN     = (By.XPATH, "//select[@aria-label='Filter customers by group']")
#     NEXT_PAGE_BTN      = (By.XPATH, "//button[normalize-space()='Next']")
#     PREV_PAGE_BTN      = (By.XPATH, "//button[normalize-space()='Prev']")
#     REFRESH_BTN        = (By.XPATH, "//button[.//svg[contains(@class, 'lucide-refresh-cw')]]")
    
#     # Table Locators
#     TABLE_ROWS         = (By.XPATH, "//table[contains(@class, 'serial-number-table')]//tbody/tr")
#     RECORD_INFO_TEXT   = (By.XPATH, "//*[contains(text(),'records')]")

#     def __init__(self, driver):
#         super().__init__(driver)
#         self.url = "https://demo.coddypro.com/clients"

#     # ==========================================
#     # HELPER METHODS
#     # ==========================================
#     def open_via_sidebar(self):
#         """Clicks the Customers item from the dashboard sidebar."""
#         self.click(self.SIDEBAR_CUSTOMERS_LINK)

#     def navigate(self):
#         """Navigates directly via URL."""
#         self.driver.get(self.url)

#     def search_customer(self, name):
#         """Types search term into the customer search input."""
#         self.send_keys(self.SEARCH_INPUT, name)

#     def filter_by_group(self, group_name):
#         """Selects a group from the drop-down."""
#         select_element = Select(self.driver.find_element(*self.GROUP_DROPDOWN))
#         select_element.select_by_visible_text(group_name)

#     def click_add_customer(self):
#         """Clicks the '+ Add customer' button."""
#         self.click(self.ADD_CUSTOMER_BTN)

#     def click_refresh(self):
#         """Clicks the table refresh icon button."""
#         self.click(self.REFRESH_BTN)

#     def get_row_count(self, timeout=10):
#         """Waits for table rows to be present in DOM and returns total count."""
#         try:
#             WebDriverWait(self.driver, timeout).until(
#                 EC.presence_of_element_located(self.TABLE_ROWS)
#             )
#             return len(self.driver.find_elements(*self.TABLE_ROWS))
#         except Exception:
#             return 0

#     def edit_customer_by_name(self, name):
#         """Clicks Edit button for a dynamic customer row."""
#         edit_btn_xpath = (
#             By.XPATH, 
#             f"//table//tbody/tr[td[1][normalize-space()='{name}']]//button[contains(., 'Edit')]"
#         )
#         self.click(edit_btn_xpath)

#     def view_customer_details_by_name(self, name):
#         """Clicks View Details button for a dynamic customer row."""
#         view_btn_xpath = (
#             By.XPATH, 
#             f"//table//tbody/tr[td[1][normalize-space()='{name}']]//button[contains(., 'View Details')]"
#         )
#         self.click(view_btn_xpath)


# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select, WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from pages.base_page import BasePage

# class CustomersPage(BasePage):
#     # ==========================================
#     # LOCATORS
#     # ==========================================
#     SALES_GROUP_TOGGLE = (
#         By.XPATH,
#         "//*[@aria-controls='sidebar-group-sales']"
#     )
#     SIDEBAR_CUSTOMERS_LINK = (
#         By.XPATH,
#         "//*[@id='sidebar-group-sales']/div[1]/a"
#     )
#     ADD_CUSTOMER_BTN = (
#         By.XPATH,
#         "//*[@id='root']/div[1]/div[3]/div/main/div/div[1]/div[2]/button[2]"
#     )
#     SEARCH_INPUT = (
#         By.XPATH,
#         "//*[@id='root']/div[1]/div[3]/div/main/div/div[2]/div/div[1]/input"
#     )
#     GROUP_DROPDOWN = (
#         By.XPATH,
#         "//*[@id='root']/div[1]/div[3]/div/main/div/div[2]/div/div[2]/select"
#     )
#     NEXT_PAGE_BTN = (
#         By.XPATH,
#         "//*[@id='root']/div[1]/div[3]/div/main/div/div[4]/div/button[2]"
#     )
#     PREV_PAGE_BTN = (
#         By.XPATH,
#         "/html/body/div/div[1]/div[3]/div/main/div/div[4]/div/button[1]"
#     )
#     REFRESH_BTN = (
#         By.XPATH,
#         "//*[@id='root']/div[1]/div[3]/div/main/div/div[1]/div[2]/button[1]"
#     )
    
#     # Table Locators - Target rows inside table tbody
#     TABLE_ROWS         = (By.XPATH, "//*[@id='root']/div[1]/div[3]/div/main/div/div[3]/div/div/table/tbody/tr")
#     RECORD_INFO_TEXT   = (By.XPATH, "//*[contains(text(),'records')]")

#     # ===== PAGE-LEVEL TODO SELECTORS =====
#     # Add the exact selectors later when you have the DOM for the remaining page actions.
#     PAGE_TITLE         = (By.XPATH, "//h1[normalize-space()='Customers']")
#     EMPTY_STATE_TEXT   = (By.XPATH, "//*[contains(text(), 'No customers') or contains(text(), 'No data')]")
#     TABLE_CONTAINER    = (By.XPATH, "//table")

#     def __init__(self, driver):
#         super().__init__(driver)
#         self.url = "https://demo.coddypro.com/clients"

#     # ==========================================
#     # HELPER METHODS
#     # ==========================================
#     def open_via_sidebar(self):
#         """Expands the Sales accordion and then navigates to Customers."""
#         sales_toggle = WebDriverWait(self.driver, 15).until(
#             EC.element_to_be_clickable(self.SALES_GROUP_TOGGLE)
#         )

#         if sales_toggle.get_attribute("aria-expanded") != "true":
#             sales_toggle.click()

#         customer_link = WebDriverWait(self.driver, 15).until(
#             EC.element_to_be_clickable(self.SIDEBAR_CUSTOMERS_LINK)
#         )
#         customer_link.click()

#         WebDriverWait(self.driver, 15).until(
#             EC.url_contains("/clients")
#         )

#     def search_customer(self, name):
#         """Types search term into the customer search input."""
#         self.send_keys(self.SEARCH_INPUT, name)

#     def filter_by_group(self, group_name):
#         """Selects a group from the drop-down."""
#         select_element = Select(self.driver.find_element(*self.GROUP_DROPDOWN))
#         select_element.select_by_visible_text(group_name)

#     def click_add_customer(self):
#         """Clicks the '+ Add customer' button."""
#         self.click(self.ADD_CUSTOMER_BTN)

#     def click_refresh(self):
#         """Clicks the table refresh icon button."""
#         refresh_btn = WebDriverWait(self.driver, 15).until(
#             EC.element_to_be_clickable(self.REFRESH_BTN)
#         )
#         refresh_btn.click()

#     def page_loaded(self):
#         """Checks whether the customer page heading is visible."""
#         return self.is_element_visible(self.PAGE_TITLE)

#     def clear_search(self):
#         """Clears the customer search field.
#             TODO: provide exact selector if this field is not the same as SEARCH_INPUT.
#         """
#         search_input = self.driver.find_element(*self.SEARCH_INPUT)
#         search_input.clear()

#     def click_next_page(self):
#         """Clicks the Next pagination button.
#             TODO: replace with exact ID/XPath from the page when available.
#         """
#         if self.NEXT_PAGE_BTN:
#             self.click(self.NEXT_PAGE_BTN)

#     def click_prev_page(self):
#         """Clicks the Previous pagination button.
#             TODO: replace with exact ID/XPath from the page when available.
#         """
#         if self.PREV_PAGE_BTN:
#             self.click(self.PREV_PAGE_BTN)

#     def get_record_count_text(self):
#         """Returns the records summary text shown on the page.
#             TODO: provide the exact locator if the summary text is not same as RECORD_INFO_TEXT.
#         """
#         try:
#             return self.driver.find_element(*self.RECORD_INFO_TEXT).text
#         except Exception:
#             return ""

#     def get_row_count(self, timeout=10):
#         """Waits for table rows to render and returns total row count."""
#         try:
#             WebDriverWait(self.driver, timeout).until(
#                 EC.presence_of_all_elements_located(self.TABLE_ROWS)
#             )
#             return len(self.driver.find_elements(*self.TABLE_ROWS))
#         except Exception:
#             return 0

# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select, WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from pages.base_page import BasePage


# class CustomersPage(BasePage):
#     # ==========================================
#     # LOCATORS (Semantic & Relative XPaths)
#     # ==========================================
#     SALES_GROUP_TOGGLE = (By.XPATH, "//*[@aria-controls='sidebar-group-sales']")
#     SIDEBAR_CUSTOMERS_LINK = (By.XPATH, "//a[@title='Customers' or contains(@href, '/clients')]")
    
#     ADD_CUSTOMER_BTN   = (By.XPATH, "//button[contains(., 'Add customer')]")
#     SEARCH_INPUT       = (By.XPATH, "//input[contains(@placeholder, 'Search customers')]")
#     GROUP_DROPDOWN     = (By.XPATH, "//select[@aria-label='Filter customers by group' or contains(@class, 'group-select')]")
    
#     NEXT_PAGE_BTN      = (By.XPATH, "//button[normalize-space()='Next']")
#     PREV_PAGE_BTN      = (By.XPATH, "//button[normalize-space()='Prev' or normalize-space()='Previous']")
#     REFRESH_BTN        = (By.XPATH, "//button[.//svg[contains(@class, 'lucide-refresh-cw')] or contains(., 'Refresh')]")
    
#     # Table Locators
#     TABLE_ROWS         = (By.XPATH, "//table//tbody/tr")
#     RECORD_INFO_TEXT   = (By.XPATH, "//*[contains(text(),'records')]")

#     PAGE_TITLE         = (By.XPATH, "//h1[normalize-space()='Customers']")
#     EMPTY_STATE_TEXT   = (By.XPATH, "//*[contains(text(), 'No customers') or contains(text(), 'No data')]")

#     def __init__(self, driver):
#         super().__init__(driver)
#         self.url = "https://demo.coddypro.com/clients"

#     # ==========================================
#     # ACTIONS
#     # ==========================================
#     def open_via_sidebar(self):
#         """Expands the Sales accordion if needed and navigates to Customers."""
#         sales_toggle = WebDriverWait(self.driver, 15).until(
#             EC.element_to_be_clickable(self.SALES_GROUP_TOGGLE)
#         )
#         if sales_toggle.get_attribute("aria-expanded") != "true":
#             sales_toggle.click()

#         customer_link = WebDriverWait(self.driver, 15).until(
#             EC.element_to_be_clickable(self.SIDEBAR_CUSTOMERS_LINK)
#         )
#         customer_link.click()

#         WebDriverWait(self.driver, 15).until(
#             EC.url_contains("/clients")
#         )

#     def search_customer(self, name):
#         """Types search term into the customer search input."""
#         self.send_keys(self.SEARCH_INPUT, name)

#     def clear_search(self):
#         """Clears the search input field."""
#         search_el = WebDriverWait(self.driver, 10).until(
#             EC.visibility_of_element_located(self.SEARCH_INPUT)
#         )
#         search_el.clear()

#     def filter_by_group(self, group_name):
#         """Selects an option from the group drop-down."""
#         dropdown_el = WebDriverWait(self.driver, 10).until(
#             EC.presence_of_element_located(self.GROUP_DROPDOWN)
#         )
#         Select(dropdown_el).select_by_visible_text(group_name)

#     def click_add_customer(self):
#         """Clicks the '+ Add customer' button."""
#         self.click(self.ADD_CUSTOMER_BTN)

#     def click_refresh(self):
#         """Clicks the table refresh icon button."""
#         self.click(self.REFRESH_BTN)

#     def click_next_page(self):
#         """Clicks the Next pagination button."""
#         self.click(self.NEXT_PAGE_BTN)

#     def click_prev_page(self):
#         """Clicks the Previous pagination button."""
#         self.click(self.PREV_PAGE_BTN)

#     def page_loaded(self):
#         """Checks whether the customer page heading is visible."""
#         return self.is_element_visible(self.PAGE_TITLE)

#     def get_record_count_text(self):
#         """Returns the records summary text shown on the page."""
#         try:
#             return WebDriverWait(self.driver, 5).until(
#                 EC.visibility_of_element_located(self.RECORD_INFO_TEXT)
#             ).text
#         except Exception:
#             return ""

#     def get_row_count(self, timeout=10):
#         """Waits for table rows to render and returns total row count."""
#         try:
#             WebDriverWait(self.driver, timeout).until(
#                 EC.presence_of_all_elements_located(self.TABLE_ROWS)
#             )
#             return len(self.driver.find_elements(*self.TABLE_ROWS))
#         except Exception:
#             return 0

#     def edit_customer_by_name(self, name):
#         """Finds the table row containing the customer name and clicks its Edit button."""
#         edit_btn_xpath = (
#             By.XPATH,
#             f"//table//tbody/tr[contains(., '{name}')]//button[contains(., 'Edit')]"
#         )
#         self.click(edit_btn_xpath)

#     def view_customer_details_by_name(self, name):
#         """Finds the table row containing the customer name and clicks View Details."""
#         view_btn_xpath = (
#             By.XPATH,
#             f"//table//tbody/tr[contains(., '{name}')]//button[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'view details')]"
#         )
#         self.click(view_btn_xpath)

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CustomersPage(BasePage):
    # ==========================================
    # LOCATORS
    # ==========================================
    SALES_GROUP_TOGGLE     = (By.XPATH, "//*[@aria-controls='sidebar-group-sales']")
    SIDEBAR_CUSTOMERS_LINK = (By.XPATH, "//a[@title='Customers' or contains(@href, '/clients')]")
    PAGE_TITLE             = (By.XPATH, "//h1[normalize-space()='Customers']")
    ADD_CUSTOMER_BTN       = (By.XPATH, "//button[contains(., 'Add customer')]")

    # Search & Group Filter
    SEARCH_INPUT   = (By.XPATH, "//input[@placeholder='Search customers by name…']")
    GROUP_DROPDOWN = (By.XPATH, "//select[@aria-label='Filter customers by group']")

    # Ask AI Locators
    ASK_AI_BTN      = (By.XPATH, "//button[contains(., 'Ask AI')]")
    AI_PROMPT_INPUT = (By.XPATH, "//input[contains(@placeholder, 'matching Acme')]")
    AI_APPLY_BTN    = (By.XPATH, "//button[contains(., 'Apply')]")

    # Pagination & Refresh
    NEXT_PAGE_BTN = (By.XPATH, "//button[normalize-space()='Next' or contains(., 'Next')]")
    PREV_PAGE_BTN = (By.XPATH, "//button[normalize-space()='Prev' or contains(., 'Prev')]")
    REFRESH_BTN   = (By.XPATH, "//button[.//svg[contains(@class, 'lucide-refresh-cw')] or contains(., 'Refresh')]")

    # Table & Info
    TABLE_ROWS       = (By.XPATH, "//table//tbody/tr")
    RECORD_INFO_TEXT = (By.XPATH, "//*[contains(text(),'records')]")

    # Context Menu (Right-Click Menu Container & Items)
    CONTEXT_MENU = (By.XPATH, "//div[@role='menu' and @aria-label='Row actions']")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://demo.coddypro.com/clients"

    # ==========================================
    # ACTIONS
    # ==========================================
    def open_via_sidebar(self):
        """Expands Sales accordion if needed and navigates to Customers."""
        sales_toggle = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.SALES_GROUP_TOGGLE)
        )
        if sales_toggle.get_attribute("aria-expanded") != "true":
            sales_toggle.click()

        customer_link = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.SIDEBAR_CUSTOMERS_LINK)
        )
        customer_link.click()
        WebDriverWait(self.driver, 15).until(EC.url_contains("/clients"))

    def search_customer(self, name):
        """Types search term into customer search input."""
        self.send_keys(self.SEARCH_INPUT, name)

    def clear_search(self):
        """Clears search input field."""
        search_el = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.SEARCH_INPUT)
        )
        search_el.clear()

    def filter_by_group(self, group_name):
        """Selects an option from the group drop-down."""
        dropdown_el = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.GROUP_DROPDOWN)
        )
        Select(dropdown_el).select_by_visible_text(group_name)

    def open_ask_ai(self):
        """Clicks the Ask AI button."""
        self.click(self.ASK_AI_BTN)

    def apply_ai_query(self, query_text):
        """Opens Ask AI, types prompt, and clicks Apply."""
        if not self.is_element_visible(self.AI_PROMPT_INPUT):
            self.open_ask_ai()
        self.send_keys(self.AI_PROMPT_INPUT, query_text)
        self.click(self.AI_APPLY_BTN)

    def right_click_customer_row(self, name):
        """Performs a right-click on table row matching customer name."""
        row_xpath = (By.XPATH, f"//table//tbody/tr[contains(., '{name}')]")
        row_element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(row_xpath)
        )
        ActionChains(self.driver).context_click(row_element).perform()

        WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located(self.CONTEXT_MENU)
        )

    def click_context_option(self, option_text):
        """Clicks a menu item inside open context menu by text."""
        item_xpath = (
            By.XPATH,
            f"//div[@role='menu']//button[@role='menuitem' and contains(., '{option_text}')]"
        )
        self.click(item_xpath)

    def is_context_option_visible(self, option_text):
        """Checks if a menu item exists inside open context menu."""
        item_xpath = (
            By.XPATH,
            f"//div[@role='menu']//button[@role='menuitem' and contains(., '{option_text}')]"
        )
        return self.is_element_visible(item_xpath)

    def click_add_customer(self):
        self.click(self.ADD_CUSTOMER_BTN)

    def click_refresh(self):
        self.click(self.REFRESH_BTN)

    def click_next_page(self):
        self.click(self.NEXT_PAGE_BTN)

    def click_prev_page(self):
        self.click(self.PREV_PAGE_BTN)

    def page_loaded(self):
        return self.is_element_visible(self.PAGE_TITLE)

    def get_row_count(self, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located(self.TABLE_ROWS)
            )
            return len(self.driver.find_elements(*self.TABLE_ROWS))
        except Exception:
            return 0