from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class TasksListPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.url = "http://demo.coddypro.com/tasks?view=today"

    # --- Header ---
    PAGE_HEADER = (By.XPATH, "//h1[contains(text(),'Tasks & Reminders')]")
    NEW_TASK_BTN = (By.XPATH, "//button[@data-shortcut='new']")
    REFRESH_BTN = (By.XPATH, "//button[@aria-label='Refresh tasks']")

    # --- Summary cards ---
    DUE_TODAY_CARD = (By.XPATH, "//button[.//span[text()='Due Today']]")
    OVERDUE_CARD = (By.XPATH, "//button[.//span[text()='Overdue']]")
    UPCOMING_CARD = (By.XPATH, "//button[.//span[text()='Upcoming']]")
    COMPLETED_CARD = (By.XPATH, "//button[.//span[text()='Completed']]")

    # --- Nav tabs ---
    TAB_TODAY = (By.XPATH, "//button[normalize-space()='Today']")
    TAB_UPCOMING = (By.XPATH, "//button[normalize-space()='Upcoming']")
    TAB_OVERDUE = (By.XPATH, "//button[normalize-space()='Overdue']")
    TAB_ALL = (By.XPATH, "//button[normalize-space()='All']")
    TAB_COMPLETED = (By.XPATH, "//button[normalize-space()='Completed']")

    # --- Search & filters ---
    SEARCH_INPUT = (By.XPATH, "//input[contains(@placeholder,'Search tasks, customers')]")
    PRIORITY_FILTER_SELECT = (By.XPATH, "//select[option[text()='All priorities']]")
    TASK_TYPE_FILTER_SELECT = (By.XPATH, "//select[option[text()='All task types']]")
    TEAM_TASKS_DROPDOWN_TRIGGER = (By.XPATH, "//button[@aria-haspopup='listbox' and .//span[contains(text(),'team tasks') or contains(@class,'truncate')]]")

    # --- Actions ---
    def open(self):
        self.driver.get(self.url)

    def refresh(self):
        self.click(self.REFRESH_BTN)

    def click_new_task(self):
        self.click(self.NEW_TASK_BTN)

    def go_to_tab(self, tab_locator):
        self.click(tab_locator)

    def search(self, text):
        self.send_keys(self.SEARCH_INPUT, text)

    def filter_by_priority(self, priority_text):
        self.select_native_dropdown(self.PRIORITY_FILTER_SELECT, priority_text)

    def filter_by_task_type(self, type_text):
        self.select_native_dropdown(self.TASK_TYPE_FILTER_SELECT, type_text)

    def filter_by_assignee(self, name_text):
        self.select_custom_dropdown(self.TEAM_TASKS_DROPDOWN_TRIGGER, name_text)

    # --- Task row (dynamic, keyed by title) ---
    def _task_row(self, title):
        return (By.XPATH, f"//button[.//span[normalize-space()='{title}']]")

    def _checkbox(self, title):
        return (By.XPATH, f"//button[@role='checkbox' and contains(@aria-label,'Mark {title} complete')]")

    def _edit_icon(self, title):
        return (By.XPATH, f"//button[@aria-label='Edit {title}']")

    def _delete_icon(self, title):
        return (By.XPATH, f"//button[@aria-label='Delete {title}']")

    def open_task(self, title):
        self.click(self._task_row(title))

    def mark_task_complete(self, title):
        self.click(self._checkbox(title))

    def edit_task_from_list(self, title):
        self.click(self._edit_icon(title))

    def delete_task_from_list(self, title):
        self.click(self._delete_icon(title))

    def is_task_visible(self, title):
        return self.is_element_visible(self._task_row(title))

    def wait_until_task_removed(self, title, timeout=15):
        """Waits for the task to actually disappear from the list after a delete —
        the app re-fetches/re-renders after actions, so a delete isn't instant.
        Do NOT use `not is_task_visible()` for this — that checks once and can
        catch the task still present mid-refresh, causing a false failure."""
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.invisibility_of_element_located(self._task_row(title)))

    # --- Delete confirmation dialog ---
    CONFIRM_DELETE_BTN = (By.XPATH, "//button[contains(@class,'bg-red-600')]")
    CONFIRM_DELETE_CANCEL_BTN = (By.XPATH, "//button[contains(@class,'bg-red-600')]/preceding-sibling::button[1]")

    def confirm_delete(self):
        self.click(self.CONFIRM_DELETE_BTN)

    def cancel_delete(self):
        self.click(self.CONFIRM_DELETE_CANCEL_BTN)