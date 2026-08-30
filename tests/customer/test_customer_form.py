import pytest
from faker import Faker
from pages.customer.customers_page import CustomersPage
from pages.customer.customer_form_page import CustomerFormPage

# Initialize fake data generator
fake = Faker()


def test_create_and_edit_customer_e2e(authenticated_driver):
    """Full end-to-end integration flow with 100% unique random data every run."""
    driver = authenticated_driver
    customers_page = CustomersPage(driver)
    form_page = CustomerFormPage(driver)

    # 1. Generate unique random dataset
    test_company = f"Corp {fake.company()} {fake.random_int(min=100, max=999)}"
    tax_id = f"TAX{fake.unique.random_number(digits=6)}"
    contact_name = fake.name()
    email = fake.unique.email()
    mobile = f"98{fake.random_number(digits=8, fix_len=True)}"  # Generates realistic 10-digit mobile
    phone = f"01-{fake.random_number(digits=7, fix_len=True)}"

    # 2. Open form & fill generated details
    customers_page.open_via_sidebar()
    customers_page.click_add_customer()

    form_page.fill_organization_details(name=test_company, group="Commercial", tax_id=tax_id)
    form_page.fill_primary_contact(
        contact_name=contact_name,
        email=email,
        mobile=mobile,
        phone=phone
    )
    form_page.fill_billing_address(address=fake.street_address(), province="Bagmati", district="Kathmandu")
    form_page.submit_create()

    # 3. Verify creation via search
    customers_page.open_via_sidebar()
    customers_page.search_customer(test_company)
    assert customers_page.get_row_count(timeout=5) >= 1, f"Failed to locate created customer: {test_company}"

    # 4. Open edit form via right-click menu
    customers_page.right_click_customer_row(test_company)
    customers_page.click_context_option("Edit customer")
    assert form_page.is_element_visible(form_page.EDIT_CUSTOMER_HEADER), "Edit Customer form failed to display."

    # 5. Generate updated company name & save
    updated_company = f"{test_company} Updated"
    form_page.fill_organization_details(name=updated_company)
    form_page.submit_save()

    # 6. Verify updated company in table
    customers_page.open_via_sidebar()
    customers_page.clear_search()
    customers_page.search_customer(updated_company)
    assert customers_page.get_row_count(timeout=5) >= 1, f"Failed to locate updated customer: {updated_company}"