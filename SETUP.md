# Setup Guide

## Quick Start

### 1. Install Dependencies

**Python Dependencies:**
```bash
pip install -r requirements.txt
```

**Node.js Dependencies:**
```bash
npm install
```

**Newman (Global Installation):**
```bash
npm install -g newman
npm install -g newman-reporter-html
```

### 2. Start the Application

```bash
python run.py
```

The application will start on `http://localhost:5000`

### 3. Verify Application is Running

**Check Web Interface:**
Open browser and navigate to: http://localhost:5000

**Check API:**
```bash
curl http://localhost:5000/api/users
```

### 4. Run Tests

**Option 1: Run Postman/Newman Tests**
```bash
newman run postman/collections/api-test-collection.json \
  -e postman/environments/dev.json \
  -r html \
  --reporter-html-export reports/newman-report.html \
  --env-var "base_url=http://localhost:5000"
```

**Option 2: Run Python Tests**
```bash
export API_BASE_URL=http://localhost:5000
export TEST_USERNAME=testuser
export TEST_PASSWORD=testpassword123
pytest tests/automated/api_tests.py -v
```

**Option 3: Run Web Tests**
```bash
pytest tests/automated/web_tests.py -v
```

## Troubleshooting

### Application Won't Start

1. **Check Python version:**
   ```bash
   python --version  # Should be 3.8+
   ```

2. **Check if port 5000 is available:**
   ```bash
   # Windows
   netstat -ano | findstr :5000
   
   # Linux/Mac
   lsof -i :5000
   ```

3. **Install missing dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Tests Failing

1. **Ensure application is running:**
   ```bash
   curl http://localhost:5000/api/users
   ```

2. **Check environment variables:**
   ```bash
   echo $API_BASE_URL
   echo $TEST_USERNAME
   ```

3. **Update Postman environment:**
   - Open `postman/environments/dev.json`
   - Set `base_url` to `http://localhost:5000`

### Database Issues

The application uses SQLite by default. If you encounter database errors:

1. Delete existing database:
   ```bash
   rm test_app.db
   ```

2. Restart the application (it will create a new database)

## Default Credentials

- **Username:** testuser
- **Password:** testpassword123

These are automatically created when the application starts for the first time.

## Environment Configuration

Create a `.env` file (optional) for custom configuration:

```env
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key
DATABASE_URL=sqlite:///test_app.db
API_BASE_URL=http://localhost:5000
TEST_USERNAME=testuser
TEST_PASSWORD=testpassword123
```

## Next Steps

1. Review test cases in `tests/manual/test-cases.md`
2. Execute manual tests
3. Run automated test suite
4. Review test reports in `reports/` directory
5. Explore the application at http://localhost:5000
