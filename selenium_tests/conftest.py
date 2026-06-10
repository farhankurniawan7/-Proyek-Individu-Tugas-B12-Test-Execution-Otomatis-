import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="function")
def driver():
    """Setup and teardown for the Chrome WebDriver."""
    # Setup Chrome options
    chrome_options = Options()
    # chrome_options.add_argument("--headless") # Uncomment to run in headless mode
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-extensions")
    
    # Initialize WebDriver using Selenium Manager (built-in in Selenium v4.6+)
    driver = webdriver.Chrome(options=chrome_options)
    
    # Implicit wait to avoid element not found errors immediately
    driver.implicitly_wait(10)
    
    yield driver
    
    # Teardown
    driver.quit()

@pytest.fixture(scope="session")
def base_url():
    """Base URL of the frontend application."""
    return "http://localhost:5173" # Assuming Vite default port
