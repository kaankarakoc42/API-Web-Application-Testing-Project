"""
Utility functions for automated tests
"""

import requests
import json
from typing import Dict, Optional


def make_api_request(
    method: str,
    url: str,
    headers: Optional[Dict] = None,
    data: Optional[Dict] = None,
    timeout: int = 10
) -> requests.Response:
    """
    Make an API request with error handling
    
    Args:
        method: HTTP method (GET, POST, PUT, DELETE)
        url: API endpoint URL
        headers: Request headers
        data: Request payload
        timeout: Request timeout in seconds
    
    Returns:
        Response object
    """
    try:
        if method.upper() == "GET":
            response = requests.get(url, headers=headers, timeout=timeout)
        elif method.upper() == "POST":
            response = requests.post(url, json=data, headers=headers, timeout=timeout)
        elif method.upper() == "PUT":
            response = requests.put(url, json=data, headers=headers, timeout=timeout)
        elif method.upper() == "DELETE":
            response = requests.delete(url, headers=headers, timeout=timeout)
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")
        
        return response
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")


def validate_response_schema(response: requests.Response, schema: Dict) -> bool:
    """
    Validate response against JSON schema
    
    Args:
        response: Response object
        schema: JSON schema dictionary
    
    Returns:
        True if valid, raises ValidationError if invalid
    """
    from jsonschema import validate, ValidationError
    
    try:
        data = response.json()
        validate(instance=data, schema=schema)
        return True
    except ValidationError as e:
        raise ValidationError(f"Schema validation failed: {e}")
    except json.JSONDecodeError:
        raise ValueError("Response is not valid JSON")


def check_response_time(response: requests.Response, max_time: float = 1.0) -> bool:
    """
    Check if response time is within acceptable limits
    
    Args:
        response: Response object
        max_time: Maximum acceptable response time in seconds
    
    Returns:
        True if response time is acceptable
    """
    response_time = response.elapsed.total_seconds()
    return response_time <= max_time


def extract_error_message(response: requests.Response) -> str:
    """
    Extract error message from response
    
    Args:
        response: Response object
    
    Returns:
        Error message string
    """
    try:
        data = response.json()
        if "error" in data:
            return data["error"]
        elif "message" in data:
            return data["message"]
        else:
            return response.text
    except:
        return response.text


def generate_test_data(prefix: str = "test") -> Dict:
    """
    Generate test data for API requests
    
    Args:
        prefix: Prefix for test data fields
    
    Returns:
        Dictionary with test data
    """
    import time
    timestamp = int(time.time())
    
    return {
        "username": f"{prefix}user{timestamp}",
        "email": f"{prefix}{timestamp}@example.com",
        "password": "SecurePass123!",
        "firstName": "Test",
        "lastName": "User"
    }
