from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class TaskFormPage(BasePage):
    """Covers both the 'New Task' and 'Edit Task' modals — same fields, different submit button."""

    def __init__(self, driver):
        super().__init__(driver)

    TITLE_INPUT = (By.XPATH, "//label[text()='Title *']/following-sibling::input")
    DESCRIPTION_TEXTAREA = (By.XPATH, "//textarea[contains(@placeholder,'Add context or next steps')]")
    TASK_TYPE_SELECT = (By.XPATH, "//label[text()='Task type']/following-sibling::select")
    STATUS_SELECT = (By.XPATH, "//label[text()='Status']/following-sibling::select")

    def _priority_btn(self, level):
        return (By.XPATH, f"//div[@class='grid grid-cols-4 gap-2']//button[normalize-space()='{level}']")

    ASSIGN_TO_DROPDOWN_TRIGGER = (By.XPATH, "//label[text()='Assign task to']/following::button[@aria-haspopup='listbox'][1]")
    DUE_DATE_INPUT = (By.XPATH, "//input[@placeholder='YYYY-MM-DD']")
    DUE_TIME_INPUT = (By.XPATH, "//input[@type='time']")
    DUE_TODAY_QUICK_BTN = (By.XPATH, "//label[text()='Due date']/following::button[normalize-space()='Today'][1]")
    DUE_TOMORROW_QUICK_BTN = (By.XPATH, "//label[text()='Due date']/following::button[normalize-space()='Tomorrow'][1]")
    NO_DUE_DATE_QUICK_BTN = (By.XPATH, "//label[text()='Due date']/following::button[normalize-space()='No due date'][1]")

    ADD_REMINDER_BTN = (By.XPATH, "//button[contains(.,'Add reminder')]")

    FREQUENCY_SELECT = (By.XPATH, "//label[text()='Frequency']/following-sibling::select")
    REPEAT_EVERY_INPUT = (By.XPATH, "//label[text()='Repeat every']/following-sibling::input")

    CREATE_TASK_BTN = (By.XPATH, "//button[@data-shortcut='submit']")
    SAVE_CHANGES_BTN = (By.XPATH, "//button[@data-shortcut='save']")
    FORM_CANCEL_BTN = (By.XPATH, "//button[normalize-space()='Cancel']")

    def fill_basic_details(self, title, description="", task_type=None, status=None):
        self.send_keys(self.TITLE_INPUT, title)
        if description:
            self.send_keys(self.DESCRIPTION_TEXTAREA, description)
        if task_type:
            self.select_native_dropdown(self.TASK_TYPE_SELECT, task_type)
        if status:
            self.select_native_dropdown(self.STATUS_SELECT, status)

    def set_priority(self, level):
        self.click(self._priority_btn(level))

    def assign_to(self, name_text):
        self.select_custom_dropdown(self.ASSIGN_TO_DROPDOWN_TRIGGER, name_text)

    def set_due_date(self, date_text):
        """date_text format: 'YYYY-MM-DD'.
        WARNING: this field opens a custom Nepali (Bikram Sambat) calendar widget —
        direct value injection may not sync with the app's internal date state reliably.
        Prefer set_due_today() / set_due_tomorrow() for tests unless you specifically
        need to test this typed-date path."""
        element = self.find(self.DUE_DATE_INPUT)
        self.scroll_into_view(element)
        self.driver.execute_script(
            "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input', {bubbles: true})); arguments[0].dispatchEvent(new Event('change', {bubbles: true}));",
            element, date_text
        )

    def set_due_time(self, time_text):
        """time_text format: 'HH:MM' 24-hour, e.g. '14:30'."""
        element = self.find(self.DUE_TIME_INPUT)
        self.scroll_into_view(element)
        self.driver.execute_script(
            "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('input', {bubbles: true}));",
            element, time_text
        )

    def set_due_today(self):
        self.click(self.DUE_TODAY_QUICK_BTN)

    def set_due_tomorrow(self):
        self.click(self.DUE_TOMORROW_QUICK_BTN)

    def set_frequency(self, frequency_text):
        self.select_native_dropdown(self.FREQUENCY_SELECT, frequency_text)

    def create_task(self):
        self.click(self.CREATE_TASK_BTN)

    def save_changes(self):
        self.click(self.SAVE_CHANGES_BTN)

    def cancel(self):
        self.click(self.FORM_CANCEL_BTN)