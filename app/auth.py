"""
Authentication utilities
"""

from flask_jwt_extended import JWTManager
from functools import wraps
from flask import jsonify
from app.models import User

jwt = JWTManager()


@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_payload):
    return jsonify({
        'error': 'Token has expired'
    }), 401


@jwt.invalid_token_loader
def invalid_token_callback(error):
    return jsonify({
        'error': 'Invalid token'
    }), 401


@jwt.unauthorized_loader
def missing_token_callback(error):
    return jsonify({
        'error': 'Authorization token is missing'
    }), 401


def get_current_user():
    """Get current authenticated user"""
    from flask_jwt_extended import get_jwt_identity
    user_id = get_jwt_identity()
    return User.query.get(user_id)
