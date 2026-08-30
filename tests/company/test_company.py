# import pytest
# from pages.company.company_page import CompanyPage

# def test_company_page_load(authenticated_driver):
#     """Verifies company profile page loads correctly with all major sections."""
#     driver = authenticated_driver
#     company_page = CompanyPage(driver)
#     company_page.open_company_page()

#     # Assert main header and action buttons are present
#     assert company_page.is_element_visible(company_page.PAGE_HEADER), "Company Profile header not displayed."
#     assert company_page.is_element_visible(company_page.SAVE_COMPANY_BTN), "'Save Company Details' button missing."
#     assert company_page.is_element_visible(company_page.SAVE_BILLING_BTN), "'Save billing address' button missing."


# def test_toggle_add_branch_form(authenticated_driver):
#     """Verifies clicking 'Add Branch' displays the inline form and 'Cancel' closes it."""
#     driver = authenticated_driver
#     company_page = CompanyPage(driver)
#     company_page.open_company_page()

#     # 1. Click Add Branch and verify form opens
#     company_page.click_add_branch()
#     assert company_page.is_branch_form_visible(), "Branch form did not expand on 'Add Branch' click."
#     assert company_page.is_element_visible(company_page.SAVE_BRANCH_BTN), "'Save Branch' button missing inside form."

#     # 2. Click Cancel to close form
#     company_page.click_cancel_branch()
#     assert company_page.is_element_visible(company_page.ADD_BRANCH_BTN), "'Add Branch' button did not restore."
import pytest
from pages.company.company_page import CompanyPage


def test_complete_company_profile_flow(authenticated_driver):
    """Verifies end-to-end data entry across all company profile sections."""
    driver = authenticated_driver
    company_page = CompanyPage(driver)
    company_page.open_company_page()

    # 1. Fill Core Details
    company_page.fill_and_save_core_details(
        name="Demo Private Limited",
        abbrev="DPL",
        tax_id="12892130",
        domain="Software",
        email="info@periwin.com",
        phone="+447350190103",
        website="https://periwin.com",
        country="United Kingdom",
        currency="NPR"
    )

    # 2. Fill Billing Address
    company_page.fill_and_save_billing_address(
        title="Head Office",
        line1="New Road",
        line2="Building 5, 2nd Floor",
        postal="44600",
        country="United Kingdom",
        province="Bagmati",
        phone="+447350190103",
        email="billing@periwin.com"
    )

    # 3. Add and Save Branch
    company_page.click(company_page.ADD_BRANCH_BTN)
    company_page.fill_and_save_branch(
        title="Kathmandu Head Office",
        address="Durbar Marg",
        city="Kathmandu",
        branch_type="Office",
        country="Nepal",
        state="Bagmati",
        phone="01-4000000",
        email="kathmandu@periwin.com"
    )

    # 4. Verify Branch Created in Table
    assert company_page.is_branch_in_table("Kathmandu Head Office"), "Branch was not saved to table."