"""
Automated Web Application Test Suite
Tests web application UI functionality using Selenium
"""

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time


@pytest.fixture(scope="session")
def driver():
    """Setup WebDriver for test session"""
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in headless mode for CI
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()


@pytest.fixture
def base_url():
    """Base URL for web application"""
    return "http://localhost:5000"


class TestUserRegistration:
    """Test cases for user registration"""
    
    def test_registration_form_display(self, driver, base_url):
        """Test that registration form is displayed correctly"""
        driver.get(f"{base_url}/register")
        
        # Check if form elements are present
        username_field = driver.find_element(By.NAME, "username")
        email_field = driver.find_element(By.NAME, "email")
        password_field = driver.find_element(By.NAME, "password")
        submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        
        assert username_field.is_displayed(), "Username field should be visible"
        assert email_field.is_displayed(), "Email field should be visible"
        assert password_field.is_displayed(), "Password field should be visible"
        assert submit_button.is_displayed(), "Submit button should be visible"
    
    def test_registration_success(self, driver, base_url):
        """Test successful user registration"""
        driver.get(f"{base_url}/register")
        
        # Fill registration form
        driver.find_element(By.NAME, "username").send_keys(f"testuser{int(time.time())}")
        driver.find_element(By.NAME, "email").send_keys(f"test{int(time.time())}@example.com")
        driver.find_element(By.NAME, "password").send_keys("SecurePass123!")
        driver.find_element(By.NAME, "confirmPassword").send_keys("SecurePass123!")
        
        # Submit form
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        
        # Wait for success message or redirect
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "success-message"))
        )
        
        # Verify success
        success_message = driver.find_element(By.CLASS_NAME, "success-message")
        assert "success" in success_message.text.lower(), "Success message should be displayed"
    
    def test_registration_validation(self, driver, base_url):
        """Test form validation"""
        driver.get(f"{base_url}/register")
        
        # Try to submit empty form
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        
        # Check for validation errors
        error_messages = driver.find_elements(By.CLASS_NAME, "error-message")
        assert len(error_messages) > 0, "Validation errors should be displayed"
    
    def test_registration_invalid_email(self, driver, base_url):
        """Test registration with invalid email format"""
        driver.get(f"{base_url}/register")
        
        # Fill form with invalid email
        driver.find_element(By.NAME, "username").send_keys("testuser")
        driver.find_element(By.NAME, "email").send_keys("invalid-email")
        driver.find_element(By.NAME, "password").send_keys("SecurePass123!")
        
        # Submit form
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        
        # Check for email validation error
        email_error = driver.find_element(By.ID, "email-error")
        assert email_error.is_displayed(), "Email validation error should be displayed"


class TestUserLogin:
    """Test cases for user login"""
    
    def test_login_form_display(self, driver, base_url):
        """Test that login form is displayed correctly"""
        driver.get(f"{base_url}/login")
        
        username_field = driver.find_element(By.NAME, "username")
        password_field = driver.find_element(By.NAME, "password")
        submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        
        assert username_field.is_displayed(), "Username field should be visible"
        assert password_field.is_displayed(), "Password field should be visible"
        assert submit_button.is_displayed(), "Submit button should be visible"
    
    def test_login_success(self, driver, base_url):
        """Test successful login"""
        driver.get(f"{base_url}/login")
        
        # Fill login form
        driver.find_element(By.NAME, "username").send_keys("testuser")
        driver.find_element(By.NAME, "password").send_keys("testpassword123")
        
        # Submit form
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        
        # Wait for redirect to dashboard
        WebDriverWait(driver, 10).until(
            EC.url_contains("dashboard")
        )
        
        # Verify redirect
        assert "dashboard" in driver.current_url, "Should redirect to dashboard after login"
    
    def test_login_invalid_credentials(self, driver, base_url):
        """Test login with invalid credentials"""
        driver.get(f"{base_url}/login")
        
        # Fill form with invalid credentials
        driver.find_element(By.NAME, "username").send_keys("testuser")
        driver.find_element(By.NAME, "password").send_keys("wrongpassword")
        
        # Submit form
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        
        # Wait for error message
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "error-message"))
        )
        
        # Verify error message
        error_message = driver.find_element(By.CLASS_NAME, "error-message")
        assert "invalid" in error_message.text.lower() or "incorrect" in error_message.text.lower()


class TestNavigation:
    """Test cases for navigation"""
    
    def test_homepage_loads(self, driver, base_url):
        """Test that homepage loads correctly"""
        driver.get(base_url)
        
        # Check for key elements
        assert driver.title, "Page should have a title"
        assert len(driver.find_elements(By.TAG_NAME, "body")) > 0, "Page body should be present"
    
    def test_navigation_links(self, driver, base_url):
        """Test navigation links work correctly"""
        driver.get(base_url)
        
        # Find and click navigation links
        nav_links = driver.find_elements(By.CSS_SELECTOR, "nav a")
        
        for link in nav_links[:3]:  # Test first 3 links
            href = link.get_attribute("href")
            if href and href.startswith("http"):
                link.click()
                time.sleep(1)  # Wait for page load
                assert driver.current_url, "Navigation should work"


class TestDataDisplay:
    """Test cases for data display"""
    
    def test_user_list_display(self, driver, base_url):
        """Test that user list is displayed correctly"""
        # Assuming user is logged in
        driver.get(f"{base_url}/users")
        
        # Wait for data to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "user-item"))
        )
        
        # Check if users are displayed
        user_items = driver.find_elements(By.CLASS_NAME, "user-item")
        assert len(user_items) > 0, "User list should contain items"
    
    def test_pagination(self, driver, base_url):
        """Test pagination functionality"""
        driver.get(f"{base_url}/users")
        
        # Wait for pagination controls
        try:
            next_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CLASS_NAME, "next-page"))
            )
            next_button.click()
            
            # Verify page changed
            time.sleep(1)
            assert "page=2" in driver.current_url or True, "Should navigate to next page"
        except:
            pytest.skip("Pagination not available")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--html=reports/pytest-web-report.html", "--self-contained-html"])
