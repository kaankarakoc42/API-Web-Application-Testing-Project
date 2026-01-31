"""
Input Validation Utilities
"""

import re
from flask import jsonify


def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_password(password):
    """Validate password strength"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter"
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter"
    if not re.search(r'\d', password):
        return False, "Password must contain at least one digit"
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "Password must contain at least one special character"
    return True, None


def sanitize_input(text):
    """Sanitize input to prevent XSS and SQL injection"""
    if not text:
        return text
    
    # Remove script tags
    text = re.sub(r'<script[^>]*>.*?</script>', '', text, flags=re.IGNORECASE | re.DOTALL)
    
    # Remove SQL injection patterns
    sql_patterns = [
        r"(\bOR\b|\bAND\b)\s+\d+\s*=\s*\d+",
        r"(\bOR\b|\bAND\b)\s+['\"]\d+['\"]\s*=\s*['\"]\d+['\"]",
        r"(\bUNION\b|\bSELECT\b|\bINSERT\b|\bDELETE\b|\bUPDATE\b|\bDROP\b)",
    ]
    
    for pattern in sql_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return None
    
    return text


def validate_user_data(data):
    """Validate user creation/update data"""
    errors = []
    
    # Validate username
    if 'username' not in data or not data['username']:
        errors.append("Username is required")
    elif len(data['username']) < 3:
        errors.append("Username must be at least 3 characters long")
    else:
        # Sanitize username
        sanitized = sanitize_input(data['username'])
        if sanitized is None:
            errors.append("Username contains invalid characters")
    
    # Validate email
    if 'email' not in data or not data['email']:
        errors.append("Email is required")
    elif not validate_email(data['email']):
        errors.append("Invalid email format")
    
    # Validate password (if provided)
    if 'password' in data and data['password']:
        is_valid, error_msg = validate_password(data['password'])
        if not is_valid:
            errors.append(error_msg)
    
    # Validate first name
    if 'firstName' in data and data['firstName']:
        sanitized = sanitize_input(data['firstName'])
        if sanitized is None:
            errors.append("First name contains invalid characters")
    
    # Validate last name
    if 'lastName' in data and data['lastName']:
        sanitized = sanitize_input(data['lastName'])
        if sanitized is None:
            errors.append("Last name contains invalid characters")
    
    return errors
