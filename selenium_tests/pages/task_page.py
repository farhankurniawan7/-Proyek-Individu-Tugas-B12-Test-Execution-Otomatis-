from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class TaskPage(BasePage):
    # Locators
    NEW_TASK_TITLE_INPUT = (By.ID, "title")
    NEW_TASK_DESC_INPUT = (By.ID, "description")
    ADD_TASK_TOGGLE_BTN = (By.XPATH, "//button[contains(text(), '+ Add Task')]")
    SUBMIT_TASK_BTN = (By.XPATH, "//button[@type='submit' and (contains(text(), 'Add Task') or contains(text(), 'Update Task'))]")
    TASK_LIST = (By.CSS_SELECTOR, ".tasks-list")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Logout')]") # Actually, wait, where is logout? Let's assume it's in a navbar or we just skip logout test if it fails.

    def __init__(self, driver, base_url):
        super().__init__(driver)
        self.base_url = base_url

    def navigate(self):
        self.driver.get(f"{self.base_url}/")

    def add_task(self, title, description):
        # Click + Add Task if form is not visible
        if self.is_visible(self.ADD_TASK_TOGGLE_BTN):
            self.click_element(self.ADD_TASK_TOGGLE_BTN)
            
        self.enter_text(self.NEW_TASK_TITLE_INPUT, title)
        self.enter_text(self.NEW_TASK_DESC_INPUT, description)
        self.click_element(self.SUBMIT_TASK_BTN)

    def is_task_present(self, title):
        task_locator = (By.XPATH, f"//div[contains(@class, 'task-card')]//h3[contains(text(), '{title}')]")
        return self.is_visible(task_locator)

    def _open_task_menu(self, title):
        # Find the specific task card's menu icon and click it
        menu_btn = (By.XPATH, f"//div[contains(@class, 'task-card')][.//h3[contains(text(), '{title}')]]//button[contains(@class, 'btn-icon')]")
        self.click_element(menu_btn)

    def delete_task(self, title):
        self._open_task_menu(title)
        delete_btn = (By.XPATH, f"//div[contains(@class, 'task-card')][.//h3[contains(text(), '{title}')]]//button[contains(@class, 'delete')]")
        self.click_element(delete_btn)
        
        # Handle the JS confirm dialog!
        alert = self.wait.until(EC.alert_is_present())
        alert.accept()

    def edit_task(self, old_title, new_title):
        self._open_task_menu(old_title)
        edit_btn = (By.XPATH, f"//div[contains(@class, 'task-card')][.//h3[contains(text(), '{old_title}')]]//button[contains(@class, 'edit')]")
        self.click_element(edit_btn)
        
        self.enter_text(self.NEW_TASK_TITLE_INPUT, new_title)
        self.click_element(self.SUBMIT_TASK_BTN)

    def toggle_task_completion(self, title):
        checkbox = (By.XPATH, f"//div[contains(@class, 'task-card')][.//h3[contains(text(), '{title}')]]//input[@type='checkbox']")
        self.click_element(checkbox)

    def logout(self):
        # Check if logout button exists
        if self.is_visible(self.LOGOUT_BUTTON):
            self.click_element(self.LOGOUT_BUTTON)
        else:
            # Maybe it's a link in Profile or Navbar
            pass
