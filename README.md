# API & Web Application Testing Project

## Software Test Intern – Practice Project

This project demonstrates comprehensive API and web application testing practices including manual and automated test cases, REST API validation using Postman and Newman, CI/CD integration, and risk-based testing approaches.

## Project Overview

- **Manual & Automated Test Cases**: Designed and executed based on acceptance criteria
- **REST API Testing**: Validated using Postman collections and Newman in CI
- **Negative Testing**: Identified auth, input validation, and rate-limit edge cases
- **Risk-Based Testing**: Applied to prioritize high-impact user flows
- **CI/CD Integration**: Automated API tests integrated into CI pipeline
- **Defect Reporting**: Comprehensive bug reports with reproducible steps and severity prioritization

## Project Structure

```
TestingProject/
├── app/                          # Flask Application (Test Target)
│   ├── __init__.py              # Application factory
│   ├── config.py                # Configuration
│   ├── models.py                # Database models
│   ├── routes.py                # API and web routes
│   ├── auth.py                  # Authentication utilities
│   ├── validators.py            # Input validation
│   ├── rate_limiter.py          # Rate limiting
│   └── templates/               # HTML templates
│       ├── base.html
│       ├── index.html
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       └── users.html
├── postman/
│   ├── collections/
│   │   └── api-test-collection.json
│   ├── environments/
│   │   ├── dev.json
│   │   ├── staging.json
│   │   └── prod.json
│   └── tests/
│       └── test-scripts.js
├── tests/
│   ├── manual/
│   │   ├── test-cases.md
│   │   └── test-execution-report.md
│   ├── automated/
│   │   ├── api_tests.py
│   │   ├── web_tests.py
│   │   └── test_utils.py
│   └── data/
│       └── test_data.json
├── ci-cd/
│   └── .github/
│       └── workflows/
│           └── api-tests.yml
├── reports/
│   └── .gitkeep
├── docs/
│   ├── risk-assessment.md
│   ├── defect-template.md
│   └── test-strategy.md
├── run.py                       # Application entry point
├── requirements.txt
├── package.json
├── .env.example
└── README.md
```

## Prerequisites

- Node.js (v14 or higher)
- Python 3.8+
- Postman CLI (Newman)
- Git

## Setup Instructions

### 1. Install Dependencies

**Python:**
```bash
pip install -r requirements.txt
```

**Node.js:**
```bash
npm install
```

**Newman (Postman CLI):**
```bash
npm install -g newman
npm install -g newman-reporter-html
```

### 2. Configure Environment

Copy the example environment file:
```bash
cp .env.example .env
```

Update `.env` file with your configuration (optional for local development).

### 3. Start the Application

**Start the Flask application:**
```bash
python run.py
```

The application will be available at:
- **Web Application:** http://localhost:5000
- **API Base URL:** http://localhost:5000/api

**Default Test User:**
- Username: `testuser`
- Password: `testpassword123`

### 4. Configure Test Environments

Update environment files in `postman/environments/` with your API endpoints:
- Set `base_url` to `http://localhost:5000` for local testing

### 5. Run Tests

**Manual Tests:**
- Review test cases in `tests/manual/test-cases.md`
- Execute tests manually and document results

**Automated API Tests (Postman/Newman):**
```powershell
# Make sure the application is running first
newman run postman/collections/api-test-collection.json `
  -e postman/environments/dev.json `
  -r html `
  --reporter-html-export reports/newman-report.html `
  --env-var "base_url=http://localhost:5000"
```

**Automated Python Tests:**
```powershell
# Set environment variables
$env:API_BASE_URL="http://localhost:5000"
$env:TEST_USERNAME="testuser"
$env:TEST_PASSWORD="testpassword123"

# Run tests
pytest tests/automated/api_tests.py -v --html=reports/pytest-report.html
```

**Web Application Tests:**
```bash
# Make sure the application is running first
pytest tests/automated/web_tests.py -v
```

**Run All Tests:**
```bash
# Run all automated tests
pytest tests/automated/ -v --html=reports/pytest-report.html
```

## CI/CD Integration

The project includes GitHub Actions workflow that runs automated API tests on:
- Push to main branch
- Pull requests
- Scheduled nightly runs

View workflow file: `.github/workflows/api-tests.yml`

## Application Features

The test application includes:

### REST API Endpoints
- `POST /api/auth/login` - User authentication
- `GET /api/users/profile` - Get current user profile
- `GET /api/users` - Get all users
- `GET /api/users/{id}` - Get user by ID
- `POST /api/users` - Create new user

### Web Application Pages
- `/` - Homepage
- `/login` - User login page
- `/register` - User registration page
- `/dashboard` - User dashboard (requires authentication)
- `/users` - Users list page (requires authentication)

### Security Features
- JWT-based authentication
- Password hashing (Werkzeug)
- Input sanitization (XSS prevention)
- SQL injection prevention
- Rate limiting on API endpoints
- CORS support

### Validation
- Email format validation
- Password strength requirements (min 8 chars, uppercase, lowercase, digit, special char)
- Required field validation
- Input sanitization

## Test Coverage

### API Testing Areas
- ✅ Authentication & Authorization
- ✅ Input Validation
- ✅ Rate Limiting
- ✅ Error Handling
- ✅ Data Integrity
- ✅ Response Time

### Web Application Testing Areas
- ✅ User Registration & Login
- ✅ Form Validation
- ✅ Navigation
- ✅ Data Display
- ✅ Error Messages

## Risk-Based Testing

High-priority test scenarios are documented in `docs/risk-assessment.md` focusing on:
- Critical user flows
- Security vulnerabilities
- Data integrity issues
- Performance bottlenecks

## Defect Reporting

Use the template in `docs/defect-template.md` for reporting bugs with:
- Clear reproduction steps
- Expected vs Actual results
- Severity and priority classification
- Screenshots/evidence

## Test Execution Reports

Test execution reports are generated in the `reports/` directory:
- Newman HTML reports for API tests
- Pytest HTML reports for automated tests
- Manual test execution reports

## Contributing

1. Create a feature branch
2. Add test cases following the existing structure
3. Run tests locally before committing
4. Submit a pull request

## License

This is a practice project for educational purposes.
