"""
API and Web Routes
"""

from flask import Blueprint, request, jsonify, render_template, redirect, url_for, session
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.models import db, User
from app.validators import validate_user_data, sanitize_input
from app.rate_limiter import limiter
from app.auth import get_current_user
from datetime import timedelta

# API Blueprint
api_bp = Blueprint('api', __name__)

# Web Blueprint
web_bp = Blueprint('web', __name__)


# ==================== API Routes ====================

@api_bp.route('/auth/login', methods=['POST'])
@limiter.limit("10 per minute")
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        username = data.get('username')
        password = data.get('password')
        
        if not username:
            return jsonify({'error': 'Username is required'}), 400
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        # Find user
        user = User.query.filter_by(username=username).first()
        
        if not user or not user.check_password(password):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        # Create access token
        access_token = create_access_token(
            identity=user.id,
            expires_delta=timedelta(hours=1)
        )
        
        return jsonify({
            'access_token': access_token,
            'token_type': 'Bearer',
            'expires_in': 3600
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/users/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get current user profile"""
    try:
        user = get_current_user()
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify(user.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/users', methods=['GET'])
@jwt_required()
@limiter.limit("30 per minute")
def get_users():
    """Get all users"""
    try:
        users = User.query.all()
        return jsonify([user.to_dict() for user in users]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/users/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    """Get user by ID"""
    try:
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify(user.to_dict()), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@api_bp.route('/users', methods=['POST'])
@jwt_required()
@limiter.limit("10 per minute")
def create_user():
    """Create new user"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        # Validate input
        errors = validate_user_data(data)
        if errors:
            return jsonify({'error': '; '.join(errors)}), 400
        
        # Check if username already exists
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'error': 'Username already exists'}), 409
        
        # Check if email already exists
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Email already exists'}), 409
        
        # Create new user
        user = User(
            username=sanitize_input(data['username']),
            email=data['email'],
            first_name=sanitize_input(data.get('firstName', '')),
            last_name=sanitize_input(data.get('lastName', ''))
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify(user.to_dict()), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@api_bp.errorhandler(429)
def ratelimit_handler(e):
    """Handle rate limit errors"""
    return jsonify({
        'error': 'Rate limit exceeded',
        'message': str(e.description)
    }), 429


@api_bp.errorhandler(405)
def method_not_allowed(e):
    """Handle method not allowed errors"""
    return jsonify({
        'error': 'Method not allowed'
    }), 405


@api_bp.errorhandler(400)
def bad_request(e):
    """Handle bad request errors"""
    return jsonify({
        'error': 'Bad request',
        'message': str(e.description) if hasattr(e, 'description') else 'Invalid request'
    }), 400


# ==================== Web Routes ====================

@web_bp.route('/')
def index():
    """Homepage"""
    return render_template('index.html')


@web_bp.route('/login', methods=['GET', 'POST'])
def login_page():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            return redirect(url_for('web.dashboard'))
        else:
            return render_template('login.html', error='Invalid credentials')
    
    return render_template('login.html')


@web_bp.route('/register', methods=['GET', 'POST'])
def register_page():
    """Registration page"""
    if request.method == 'POST':
        data = {
            'username': request.form.get('username'),
            'email': request.form.get('email'),
            'password': request.form.get('password'),
            'firstName': request.form.get('firstName'),
            'lastName': request.form.get('lastName')
        }
        
        errors = validate_user_data(data)
        
        if errors:
            return render_template('register.html', errors=errors)
        
        if User.query.filter_by(username=data['username']).first():
            return render_template('register.html', errors=['Username already exists'])
        
        if User.query.filter_by(email=data['email']).first():
            return render_template('register.html', errors=['Email already exists'])
        
        user = User(
            username=sanitize_input(data['username']),
            email=data['email'],
            first_name=sanitize_input(data.get('firstName', '')),
            last_name=sanitize_input(data.get('lastName', ''))
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return render_template('register.html', success='Registration successful! Please login.')
    
    return render_template('register.html')


@web_bp.route('/dashboard')
def dashboard():
    """Dashboard page"""
    if 'user_id' not in session:
        return redirect(url_for('web.login_page'))
    
    user = User.query.get(session['user_id'])
    return render_template('dashboard.html', user=user)


@web_bp.route('/users')
def users_page():
    """Users list page"""
    if 'user_id' not in session:
        return redirect(url_for('web.login_page'))
    
    users = User.query.all()
    return render_template('users.html', users=users)


@web_bp.route('/logout')
def logout():
    """Logout"""
    session.clear()
    return redirect(url_for('web.index'))
