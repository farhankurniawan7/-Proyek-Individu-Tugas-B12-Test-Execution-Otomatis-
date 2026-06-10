import pytest
import time
from pages.auth_page import AuthPage
from selenium.webdriver.common.by import By

@pytest.mark.parametrize("username,password", [
    ("johndoe", "password123"),
    ("janedoe", "password456")
])
def test_login_existing_users(driver, base_url, username, password):
    """Test login with the existing seed accounts from the database"""
    auth_page = AuthPage(driver, base_url)
    auth_page.navigate_to_login()
    
    auth_page.login(username, password)
    
    time.sleep(2) # Wait for redirect
    assert "login" not in driver.current_url

def test_register_success(driver, base_url):
    auth_page = AuthPage(driver, base_url)
    auth_page.navigate_to_register()
    
    # Use a unique email for testing
    unique_email = f"testuser_{int(time.time())}@example.com"
    auth_page.register(unique_email, "uiuser", "password123")
    
    # Assert successful registration redirects to login or dashboard
    # Wait for URL to change or login form to appear
    assert "login" in driver.current_url or auth_page.is_visible(AuthPage.LOGIN_BUTTON)

def test_register_duplicate_email(driver, base_url):
    auth_page = AuthPage(driver, base_url)
    auth_page.navigate_to_register()
    
    unique_email = f"duplicate_{int(time.time())}@example.com"
    unique_user = f"uiuser_{int(time.time())}"
    auth_page.register(unique_email, unique_user, "password123")
    time.sleep(1) # Wait for successful registration to redirect
    
    auth_page.navigate_to_register()
    auth_page.register(unique_email, "anotheruser", "password123")
    time.sleep(1) # Wait for error to appear
    
    # Check for error message
    error = auth_page.get_error_message()
    assert error is not None

def test_register_empty_input(driver, base_url):
    auth_page = AuthPage(driver, base_url)
    auth_page.navigate_to_register()
    
    auth_page.register("", "", "")
    
    # HTML5 validation might prevent submission, or backend returns error
    # Check if we are still on the register page
    assert "register" in driver.current_url

def test_login_success(driver, base_url):
    auth_page = AuthPage(driver, base_url)
    # First register a user
    auth_page.navigate_to_register()
    unique_user = f"loginsuccess_{int(time.time())}"
    auth_page.register(f"{unique_user}@example.com", unique_user, "password123")
    time.sleep(2)
    
    auth_page.navigate_to_login()
    auth_page.login(unique_user, "password123")
    
    # Wait for dashboard/tasks page
    time.sleep(2) # Basic wait, could be improved with Explicit Waits
    assert "login" not in driver.current_url

def test_login_wrong_password(driver, base_url):
    auth_page = AuthPage(driver, base_url)
    # Register first
    auth_page.navigate_to_register()
    unique_user = f"wrongpwd_{int(time.time())}"
    auth_page.register(f"{unique_user}@example.com", unique_user, "password123")
    time.sleep(2)

    auth_page.navigate_to_login()
    auth_page.login(unique_user, "wrongpassword")
    time.sleep(1)
    
    error = auth_page.get_error_message()
    assert error is not None

def test_login_unregistered_email(driver, base_url):
    auth_page = AuthPage(driver, base_url)
    auth_page.navigate_to_login()
    
    unique_user = f"notfound_{int(time.time())}"
    auth_page.login(unique_user, "password123")
    time.sleep(1)
    
    error = auth_page.get_error_message()
    assert error is not None
