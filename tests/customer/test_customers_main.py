# import pytest
# from faker import Faker
# from pages.customers_page import CustomersPage
# from pages.customer_form_page import CustomerFormPage

# fake = Faker()


# def test_customers_page_load_and_controls(authenticated_driver):
#     """Verifies page load, initial table rows, and main UI controls."""
#     driver = authenticated_driver
#     customers_page = CustomersPage(driver)
#     customers_page.open_via_sidebar()

#     assert customers_page.page_loaded(), "Customers page failed to load or title is missing."
#     assert customers_page.get_row_count(timeout=10) > 0, "Expected customer table to display rows."

#     # Core UI elements checking
#     assert customers_page.is_element_visible(customers_page.SEARCH_INPUT), "Search input not visible."
#     assert customers_page.is_element_visible(customers_page.GROUP_DROPDOWN), "Group dropdown not visible."
#     assert customers_page.is_element_visible(customers_page.ADD_CUSTOMER_BTN), "Add customer button not visible."
#     assert customers_page.is_element_visible(customers_page.ASK_AI_BTN), "Ask AI button not visible."
#     assert customers_page.is_element_visible(customers_page.NEXT_PAGE_BTN), "Next page button not visible."
#     assert customers_page.is_element_visible(customers_page.PREV_PAGE_BTN), "Prev page button not visible."


# def test_customer_search_and_filter(authenticated_driver):
#     """Verifies customer table search and group filter."""
#     driver = authenticated_driver
#     customers_page = CustomersPage(driver)
#     customers_page.open_via_sidebar()

#     # Create a dynamic record to ensure search target exists
#     target_company = f"Search Test {fake.company()} {fake.random_int(min=100, max=999)}"
#     customers_page.click_add_customer()
    
#     form_page = CustomerFormPage(driver)
#     form_page.fill_organization_details(name=target_company, group="Commercial")
#     form_page.submit_create()

#     # Search filter validation
#     customers_page.open_via_sidebar()
#     customers_page.search_customer(target_company)
#     assert customers_page.get_row_count(timeout=5) >= 1, f"Expected rows for '{target_company}', but none returned."

#     # Clear search & group dropdown filter
#     customers_page.clear_search()
#     customers_page.filter_by_group("Commercial")
#     assert customers_page.get_row_count(timeout=5) >= 1, "Expected commercial customers to display."


# def test_right_click_context_menu_options(authenticated_driver):
#     """Verifies all 5 context menu options appear for a customer with contact info."""
#     driver = authenticated_driver
#     customers_page = CustomersPage(driver)
#     customers_page.open_via_sidebar()

#     # 1. Search for existing customer that has both phone and email
#     search_term = "Acme Testing Corp Updated"
#     customers_page.search_customer(search_term)

#     # 2. Ensure row appears and right-click it
#     assert customers_page.get_row_count(timeout=5) >= 1, f"Customer '{search_term}' not found in table."
#     customers_page.right_click_customer_row(search_term)

#     # 3. Validate that all 5 context menu items are displayed
#     assert customers_page.is_context_option_visible("View details"), "'View details' missing."
#     assert customers_page.is_context_option_visible("Edit customer"), "'Edit customer' missing."
#     assert customers_page.is_context_option_visible("WhatsApp customer"), "'WhatsApp customer' missing."
#     assert customers_page.is_context_option_visible("Email customer"), "'Email customer' missing."
#     assert customers_page.is_context_option_visible("Copy link"), "'Copy link' missing."
import pytest
from faker import Faker
from pages.customer.customers_page import CustomersPage
from pages.customer.customer_form_page import CustomerFormPage
from pages.customer.customer_details_page import CustomerDetailsPage

fake = Faker()


def test_customers_page_load_and_controls(authenticated_driver):
    """Verifies page load, initial table rows, and main UI controls."""
    driver = authenticated_driver
    customers_page = CustomersPage(driver)
    customers_page.open_via_sidebar()

    assert customers_page.page_loaded(), "Customers page failed to load or title is missing."
    assert customers_page.get_row_count(timeout=10) > 0, "Expected customer table to display rows."

    # Core UI elements checking
    assert customers_page.is_element_visible(customers_page.SEARCH_INPUT), "Search input not visible."
    assert customers_page.is_element_visible(customers_page.GROUP_DROPDOWN), "Group dropdown not visible."
    assert customers_page.is_element_visible(customers_page.ADD_CUSTOMER_BTN), "Add customer button not visible."
    assert customers_page.is_element_visible(customers_page.ASK_AI_BTN), "Ask AI button not visible."
    assert customers_page.is_element_visible(customers_page.NEXT_PAGE_BTN), "Next page button not visible."
    assert customers_page.is_element_visible(customers_page.PREV_PAGE_BTN), "Prev page button not visible."


def test_customer_search_and_filter(authenticated_driver):
    """Verifies customer table search and group filter using existing records."""
    driver = authenticated_driver
    customers_page = CustomersPage(driver)
    customers_page.open_via_sidebar()

    # 1. Search filter check using existing customer
    target_company = "Acme Testing Corp Updated"
    customers_page.search_customer(target_company)
    assert customers_page.get_row_count(timeout=5) >= 1, f"Expected rows for '{target_company}', but none returned."

    # 2. Clear search & test group dropdown filter
    customers_page.clear_search()
    customers_page.filter_by_group("Commercial")
    assert customers_page.get_row_count(timeout=5) >= 1, "Expected commercial customers to display."

def test_right_click_context_menu_options(authenticated_driver):
    """Verifies all 5 context menu options appear for a customer with contact info."""
    driver = authenticated_driver
    customers_page = CustomersPage(driver)
    customers_page.open_via_sidebar()

    # 1. Search for existing customer that has both phone and email
    search_term = "Acme Testing Corp Updated"
    customers_page.search_customer(search_term)

    # 2. Ensure row appears and right-click it
    assert customers_page.get_row_count(timeout=5) >= 1, f"Customer '{search_term}' not found in table."
    customers_page.right_click_customer_row(search_term)

    # 3. Validate that all 5 context menu items are displayed
    assert customers_page.is_context_option_visible("View details"), "'View details' missing."
    assert customers_page.is_context_option_visible("Edit customer"), "'Edit customer' missing."
    assert customers_page.is_context_option_visible("WhatsApp customer"), "'WhatsApp customer' missing."
    assert customers_page.is_context_option_visible("Email customer"), "'Email customer' missing."
    assert customers_page.is_context_option_visible("Copy link"), "'Copy link' missing."


def test_view_customer_details_page(authenticated_driver):
    """Navigates to customer details via right-click menu and verifies page load & layout elements."""
    driver = authenticated_driver
    customers_page = CustomersPage(driver)
    customers_page.open_via_sidebar()

    # 1. Locate customer and open context menu
    search_term = "Acme Testing Corp Updated"
    customers_page.search_customer(search_term)
    assert customers_page.get_row_count(timeout=5) >= 1, f"Customer '{search_term}' not found in table."
    customers_page.right_click_customer_row(search_term)

    # 2. Click "View details" option
    customers_page.click_context_option("View details")

    # 3. Verify Details Page loaded header, cards, and buttons
    details_page = CustomerDetailsPage(driver)
    assert details_page.is_details_page_loaded(search_term), "Failed to load customer details page."
    assert details_page.is_element_visible(details_page.VIEW_LEDGER_BTN), "'View ledger' button missing."
    assert details_page.is_element_visible(details_page.EDIT_CUSTOMER_BTN), "'Edit customer' button missing."
    assert details_page.is_element_visible(details_page.NEW_INVOICE_BTN), "'New Invoice' button missing."
    assert details_page.is_element_visible(details_page.CONTACT_DETAILS_CARD), "'Contact details' card missing."
    assert details_page.is_element_visible(details_page.BILLING_IDENTITY_CARD), "'Billing identity' card missing."