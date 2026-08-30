from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class TaskDetailPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    COMMENT_INPUT = (By.XPATH, "//input[contains(@placeholder,'Add a business update')]")
    ADD_COMMENT_BTN = (By.XPATH, "//input[contains(@placeholder,'Add a business update')]/following-sibling::button")
    EDIT_BTN = (By.XPATH, "//button[normalize-space()='Edit']")
    CANCEL_BTN = (By.XPATH, "//button[normalize-space()='Cancel']")
    ACTIVITY_LOG = (By.XPATH, "//h4[text()='Activity']/following-sibling::*")

    def add_comment(self, text):
        self.send_keys(self.COMMENT_INPUT, text)
        self.click(self.ADD_COMMENT_BTN)

    def open_edit(self):
        self.click(self.EDIT_BTN)

    def close(self):
        self.click(self.CANCEL_BTN)