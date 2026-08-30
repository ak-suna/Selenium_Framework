# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# class BasePage:
#     def __init__(self, driver):
#         self.driver = driver
#         self.wait = WebDriverWait(driver, 10)

#     def find(self, locator):
#         return self.wait.until(EC.presence_of_element_located(locator))

#     def click(self, locator):
#         self.wait.until(EC.element_to_be_clickable(locator)).click()

#     def send_keys(self, locator, text):
#         element = self.find(locator)
#         element.clear()
#         element.send_keys(text)

#     def is_element_visible(self, locator):
#         try:
#             return bool(self.wait.until(EC.visibility_of_element_located(locator)))
#         except:
#             return False
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, slow_mo=0.3):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.slow_mo = slow_mo

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def scroll_into_view(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.2)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.scroll_into_view(element)
        if self.slow_mo > 0:
            time.sleep(self.slow_mo)
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    def send_keys(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        self.scroll_into_view(element)
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)
        if self.slow_mo > 0:
            time.sleep(0.2)
        element.send_keys(text)
        if self.slow_mo > 0:
            time.sleep(self.slow_mo)

    def select_native_dropdown(self, locator, option_text):
        """Handles standard HTML select elements like Province and District."""
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.scroll_into_view(element)

        select = Select(element)
        try:
            select.select_by_visible_text(option_text)
            time.sleep(0.3)
            return
        except Exception:
            pass

        try:
            select.select_by_value(option_text)
            time.sleep(0.3)
            return
        except Exception:
            pass

        for option in element.find_elements(By.TAG_NAME, "option"):
            if option.text.strip() == option_text.strip() or option.get_attribute("value") == option_text.strip():
                self.driver.execute_script(
                    "arguments[0].value = arguments[1]; arguments[0].dispatchEvent(new Event('change', {bubbles: true}));",
                    element,
                    option.get_attribute("value")
                )
                time.sleep(0.3)
                return

        raise TimeoutError(f"Native dropdown option '{option_text}' was not found.")

    def select_custom_dropdown(self, trigger_locator, option_text):
        """Handles searchable custom dropdowns such as Country and branch country selectors."""
        self.click(trigger_locator)
        time.sleep(0.5)

        normalized_text = option_text.strip()
        search_xpath = (
            "//input[contains(@placeholder,'Search') or contains(@aria-label,'Search') or @role='combobox' "
            "or contains(@name,'search') or contains(@class,'search')][not(ancestor::*[contains(@class,'hidden')])]"
        )

        try:
            search_input = self.wait.until(EC.visibility_of_element_located((By.XPATH, search_xpath)))
            search_input.clear()
            search_input.send_keys(normalized_text)
            time.sleep(0.4)
        except Exception:
            pass

        option_xpath = (
            f"//*[@role='option' and normalize-space(.)='{normalized_text}'] | "
            f"//*[@role='option' and contains(normalize-space(.), '{normalized_text}')] | "
            f"//div[contains(@role,'option') and normalize-space(.)='{normalized_text}'] | "
            f"//li[contains(normalize-space(.), '{normalized_text}')] | "
            f"//button[contains(normalize-space(.), '{normalized_text}')]"
        )

        try:
            option = self.wait.until(EC.element_to_be_clickable((By.XPATH, option_xpath)))
            self.driver.execute_script("arguments[0].click();", option)
            return
        except Exception:
            pass

        matches = self.driver.find_elements(By.XPATH, option_xpath)
        if matches:
            self.driver.execute_script("arguments[0].click();", matches[0])
            return

        raise TimeoutError(f"Dropdown option '{option_text}' was not found or not clickable.")

    def is_element_visible(self, locator):
        try:
            return bool(self.wait.until(EC.visibility_of_element_located(locator)))
        except Exception:
            return False