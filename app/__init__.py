"""
Test Application - REST API and Web Application
This application is designed to be tested by the test suite
"""

from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.routes import api_bp, web_bp
from app.models import db, User
from app.auth import jwt
from app.rate_limiter import limiter


def create_app(config_class=Config):
    """Application factory"""
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    limiter.init_app(app)
    CORS(app)
    
    # Register blueprints
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(web_bp)
    
    # Create database tables
    with app.app_context():
        db.create_all()
        # Create default test user if not exists
        if not User.query.filter_by(username='testuser').first():
            test_user = User(
                username='testuser',
                email='test@example.com',
                first_name='Test',
                last_name='User'
            )
            test_user.set_password('testpassword123')
            db.session.add(test_user)
            db.session.commit()
    
    return app
