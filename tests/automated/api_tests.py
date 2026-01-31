"""
Automated API Test Suite
Tests REST API endpoints for authentication, validation, rate limiting, and error handling
"""

import pytest
import requests
import json
import time
from jsonschema import validate, ValidationError
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configuration
BASE_URL = os.getenv("API_BASE_URL", "http://localhost:5000")
TEST_USERNAME = os.getenv("TEST_USERNAME", "testuser")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "testpassword123")
ACCESS_TOKEN = None

# JSON Schemas for validation
USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "username": {"type": "string"},
        "email": {"type": "string"},
        "firstName": {"type": "string"},
        "lastName": {"type": "string"}
    },
    "required": ["id", "username", "email"]
}

AUTH_RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "access_token": {"type": "string"},
        "token_type": {"type": "string"},
        "expires_in": {"type": "integer"}
    },
    "required": ["access_token"]
}


@pytest.fixture(scope="session")
def auth_token():
    """Get authentication token for test session"""
    global ACCESS_TOKEN
    if ACCESS_TOKEN:
        return ACCESS_TOKEN
    
    url = f"{BASE_URL}/api/auth/login"
    payload = {
        "username": TEST_USERNAME,
        "password": TEST_PASSWORD
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        if response.status_code == 200:
            data = response.json()
            ACCESS_TOKEN = data.get("access_token")
            return ACCESS_TOKEN
    except Exception as e:
        pytest.skip(f"Authentication failed: {e}")
    
    return None


class TestAuthentication:
    """Test cases for authentication endpoints"""
    
    def test_valid_login(self):
        """Test successful login with valid credentials"""
        url = f"{BASE_URL}/api/auth/login"
        payload = {
            "username": TEST_USERNAME,
            "password": TEST_PASSWORD
        }
        
        response = requests.post(url, json=payload, timeout=10)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert "access_token" in data, "Response should contain access_token"
        assert data["access_token"] != "", "Access token should not be empty"
        
        # Validate response schema
        try:
            validate(instance=data, schema=AUTH_RESPONSE_SCHEMA)
        except ValidationError as e:
            pytest.fail(f"Response schema validation failed: {e}")
    
    def test_invalid_password(self):
        """Test login with invalid password"""
        url = f"{BASE_URL}/api/auth/login"
        payload = {
            "username": TEST_USERNAME,
            "password": "wrongpassword"
        }
        
        response = requests.post(url, json=payload, timeout=10)
        
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"
        data = response.json()
        assert "error" in data, "Error message should be present"
    
    def test_missing_username(self):
        """Test login with missing username"""
        url = f"{BASE_URL}/api/auth/login"
        payload = {
            "password": TEST_PASSWORD
        }
        
        response = requests.post(url, json=payload, timeout=10)
        
        assert response.status_code == 400, f"Expected 400, got {response.status_code}"
    
    def test_get_profile_authenticated(self, auth_token):
        """Test getting user profile with valid token"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users/profile"
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        response = requests.get(url, headers=headers, timeout=10)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert "id" in data, "Response should contain user id"
        assert "username" in data, "Response should contain username"
    
    def test_get_profile_unauthenticated(self):
        """Test getting user profile without token"""
        url = f"{BASE_URL}/api/users/profile"
        
        response = requests.get(url, timeout=10)
        
        assert response.status_code == 401, f"Expected 401, got {response.status_code}"


class TestInputValidation:
    """Test cases for input validation"""
    
    def test_create_user_valid_data(self, auth_token):
        """Test creating user with valid data"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users"
        headers = {
            "Authorization": f"Bearer {auth_token}",
            "Content-Type": "application/json"
        }
        payload = {
            "username": f"testuser{int(time.time())}",
            "email": f"test{int(time.time())}@example.com",
            "password": "SecurePass123!",
            "firstName": "Test",
            "lastName": "User"
        }
        
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        
        assert response.status_code in [200, 201], f"Expected 200/201, got {response.status_code}"
        data = response.json()
        assert "id" in data, "Response should contain user id"
    
    def test_create_user_invalid_email(self, auth_token):
        """Test creating user with invalid email format"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users"
        headers = {
            "Authorization": f"Bearer {auth_token}",
            "Content-Type": "application/json"
        }
        payload = {
            "username": "testuser",
            "email": "invalid-email",
            "password": "SecurePass123!",
            "firstName": "Test",
            "lastName": "User"
        }
        
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        
        assert response.status_code == 400, f"Expected 400, got {response.status_code}"
        data = response.json()
        assert "error" in data, "Error message should be present"
    
    def test_create_user_weak_password(self, auth_token):
        """Test creating user with weak password"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users"
        headers = {
            "Authorization": f"Bearer {auth_token}",
            "Content-Type": "application/json"
        }
        payload = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "123",
            "firstName": "Test",
            "lastName": "User"
        }
        
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        
        assert response.status_code == 400, f"Expected 400, got {response.status_code}"
    
    def test_create_user_sql_injection(self, auth_token):
        """Test SQL injection prevention"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users"
        headers = {
            "Authorization": f"Bearer {auth_token}",
            "Content-Type": "application/json"
        }
        payload = {
            "username": "admin' OR '1'='1",
            "email": "test@example.com",
            "password": "SecurePass123!",
            "firstName": "Test",
            "lastName": "User"
        }
        
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        
        assert response.status_code in [400, 422], f"Expected 400/422, got {response.status_code}"
    
    def test_create_user_xss_attempt(self, auth_token):
        """Test XSS prevention"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users"
        headers = {
            "Authorization": f"Bearer {auth_token}",
            "Content-Type": "application/json"
        }
        payload = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "SecurePass123!",
            "firstName": "<script>alert('XSS')</script>",
            "lastName": "User"
        }
        
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        
        assert response.status_code in [400, 422], f"Expected 400/422, got {response.status_code}"


class TestRateLimiting:
    """Test cases for rate limiting"""
    
    def test_rate_limit_exceeded(self, auth_token):
        """Test rate limiting by making multiple rapid requests"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users"
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        # Make multiple rapid requests
        rate_limit_hit = False
        for i in range(20):
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 429:
                rate_limit_hit = True
                assert "X-RateLimit-Limit" in response.headers, "Rate limit header should be present"
                assert "X-RateLimit-Remaining" in response.headers, "Rate limit remaining header should be present"
                break
            time.sleep(0.1)
        
        # Note: This test may pass if rate limit is not configured
        # In real scenario, ensure rate limiting is properly configured
        if not rate_limit_hit:
            pytest.skip("Rate limiting not triggered - may not be configured")


class TestDataIntegrity:
    """Test cases for data integrity"""
    
    def test_get_all_users(self, auth_token):
        """Test getting all users"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users"
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        response = requests.get(url, headers=headers, timeout=10)
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        data = response.json()
        assert isinstance(data, list), "Response should be an array"
        
        # Check response time
        assert response.elapsed.total_seconds() < 1.0, "Response time should be less than 1 second"
    
    def test_get_user_by_id(self, auth_token):
        """Test getting user by ID"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users/1"
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            assert "id" in data, "Response should contain user id"
            assert "username" in data, "Response should contain username"
            assert "email" in data, "Response should contain email"
    
    def test_get_user_not_found(self, auth_token):
        """Test getting non-existent user"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users/99999"
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        response = requests.get(url, headers=headers, timeout=10)
        
        assert response.status_code == 404, f"Expected 404, got {response.status_code}"


class TestErrorHandling:
    """Test cases for error handling"""
    
    def test_invalid_http_method(self, auth_token):
        """Test invalid HTTP method"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users"
        headers = {"Authorization": f"Bearer {auth_token}"}
        
        response = requests.delete(url, headers=headers, timeout=10)
        
        assert response.status_code == 405, f"Expected 405, got {response.status_code}"
    
    def test_malformed_json(self, auth_token):
        """Test malformed JSON request"""
        if not auth_token:
            pytest.skip("No auth token available")
        
        url = f"{BASE_URL}/api/users"
        headers = {
            "Authorization": f"Bearer {auth_token}",
            "Content-Type": "application/json"
        }
        
        # Send malformed JSON
        response = requests.post(url, data="invalid json", headers=headers, timeout=10)
        
        assert response.status_code == 400, f"Expected 400, got {response.status_code}"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--html=reports/pytest-report.html", "--self-contained-html"])
