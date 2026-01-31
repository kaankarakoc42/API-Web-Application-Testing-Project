# Manual Test Cases

## Test Case Documentation

This document contains manual test cases for API and Web Application testing.

---

## Test Case ID: TC-001
**Test Case Name:** Valid User Login  
**Priority:** High  
**Test Type:** Functional  
**Module:** Authentication

### Preconditions:
- User account exists in the system
- API endpoint is accessible

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to POST
3. Enter endpoint: `/api/auth/login`
4. Add request body:
   ```json
   {
     "username": "testuser",
     "password": "testpassword123"
   }
   ```
5. Send request

### Expected Result:
- Status code: 200 OK
- Response contains `access_token`
- Response time < 500ms

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-002
**Test Case Name:** Invalid Password Login  
**Priority:** High  
**Test Type:** Negative  
**Module:** Authentication

### Preconditions:
- User account exists in the system

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to POST
3. Enter endpoint: `/api/auth/login`
4. Add request body with wrong password:
   ```json
   {
     "username": "testuser",
     "password": "wrongpassword"
   }
   ```
5. Send request

### Expected Result:
- Status code: 401 Unauthorized
- Error message indicating invalid credentials

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-003
**Test Case Name:** Missing Username Field  
**Priority:** Medium  
**Test Type:** Validation  
**Module:** Authentication

### Preconditions:
- API endpoint is accessible

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to POST
3. Enter endpoint: `/api/auth/login`
4. Add request body without username:
   ```json
   {
     "password": "testpassword123"
   }
   ```
5. Send request

### Expected Result:
- Status code: 400 Bad Request
- Validation error message for missing username

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-004
**Test Case Name:** Get User Profile - Authenticated  
**Priority:** High  
**Test Type:** Functional  
**Module:** User Management

### Preconditions:
- Valid access token obtained from login

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to GET
3. Enter endpoint: `/api/users/profile`
4. Add Authorization header: `Bearer {access_token}`
5. Send request

### Expected Result:
- Status code: 200 OK
- Response contains user data (id, username, email)
- Response time < 1000ms

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-005
**Test Case Name:** Get User Profile - Unauthenticated  
**Priority:** High  
**Test Type:** Security  
**Module:** User Management

### Preconditions:
- API endpoint is accessible

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to GET
3. Enter endpoint: `/api/users/profile`
4. Do NOT add Authorization header
5. Send request

### Expected Result:
- Status code: 401 Unauthorized
- Error message indicating authentication required

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-006
**Test Case Name:** Create User - Valid Data  
**Priority:** High  
**Test Type:** Functional  
**Module:** User Management

### Preconditions:
- Valid access token with admin/user creation permissions

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to POST
3. Enter endpoint: `/api/users`
4. Add Authorization header: `Bearer {access_token}`
5. Add request body:
   ```json
   {
     "username": "newuser",
     "email": "newuser@example.com",
     "password": "SecurePass123!",
     "firstName": "New",
     "lastName": "User"
   }
   ```
6. Send request

### Expected Result:
- Status code: 201 Created
- Response contains created user data with ID

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-007
**Test Case Name:** Create User - Invalid Email Format  
**Priority:** Medium  
**Test Type:** Validation  
**Module:** User Management

### Preconditions:
- Valid access token

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to POST
3. Enter endpoint: `/api/users`
4. Add Authorization header: `Bearer {access_token}`
5. Add request body with invalid email:
   ```json
   {
     "username": "testuser",
     "email": "invalid-email",
     "password": "SecurePass123!",
     "firstName": "Test",
     "lastName": "User"
   }
   ```
6. Send request

### Expected Result:
- Status code: 400 Bad Request
- Validation error message for invalid email format

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-008
**Test Case Name:** Create User - Weak Password  
**Priority:** Medium  
**Test Type:** Validation  
**Module:** User Management

### Preconditions:
- Valid access token

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to POST
3. Enter endpoint: `/api/users`
4. Add Authorization header: `Bearer {access_token}`
5. Add request body with weak password:
   ```json
   {
     "username": "testuser",
     "email": "test@example.com",
     "password": "123",
     "firstName": "Test",
     "lastName": "User"
   }
   ```
6. Send request

### Expected Result:
- Status code: 400 Bad Request
- Validation error message for weak password

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-009
**Test Case Name:** SQL Injection Prevention  
**Priority:** Critical  
**Test Type:** Security  
**Module:** User Management

### Preconditions:
- Valid access token

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to POST
3. Enter endpoint: `/api/users`
4. Add Authorization header: `Bearer {access_token}`
5. Add request body with SQL injection attempt:
   ```json
   {
     "username": "admin' OR '1'='1",
     "email": "test@example.com",
     "password": "SecurePass123!",
     "firstName": "Test",
     "lastName": "User"
   }
   ```
6. Send request

### Expected Result:
- Status code: 400 or 422
- SQL injection attempt is blocked
- Error message returned

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-010
**Test Case Name:** XSS Prevention  
**Priority:** Critical  
**Test Type:** Security  
**Module:** User Management

### Preconditions:
- Valid access token

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to POST
3. Enter endpoint: `/api/users`
4. Add Authorization header: `Bearer {access_token}`
5. Add request body with XSS attempt:
   ```json
   {
     "username": "testuser",
     "email": "test@example.com",
     "password": "SecurePass123!",
     "firstName": "<script>alert('XSS')</script>",
     "lastName": "User"
   }
   ```
6. Send request

### Expected Result:
- Status code: 400 or 422
- XSS attempt is blocked
- Error message returned

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-011
**Test Case Name:** Rate Limiting  
**Priority:** Medium  
**Test Type:** Performance  
**Module:** API

### Preconditions:
- Valid access token
- Rate limiting is configured

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to GET
3. Enter endpoint: `/api/users`
4. Add Authorization header: `Bearer {access_token}`
5. Send multiple rapid requests (20+ requests in quick succession)
6. Observe response

### Expected Result:
- After rate limit threshold, status code: 429 Too Many Requests
- Response headers include: `X-RateLimit-Limit` and `X-RateLimit-Remaining`
- Appropriate error message

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-012
**Test Case Name:** Get All Users  
**Priority:** High  
**Test Type:** Functional  
**Module:** User Management

### Preconditions:
- Valid access token
- Users exist in the system

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to GET
3. Enter endpoint: `/api/users`
4. Add Authorization header: `Bearer {access_token}`
5. Send request

### Expected Result:
- Status code: 200 OK
- Response is an array of user objects
- Response time < 1000ms
- Each user object contains required fields

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-013
**Test Case Name:** Get User by ID - Not Found  
**Priority:** Medium  
**Test Type:** Error Handling  
**Module:** User Management

### Preconditions:
- Valid access token

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to GET
3. Enter endpoint: `/api/users/99999`
4. Add Authorization header: `Bearer {access_token}`
5. Send request

### Expected Result:
- Status code: 404 Not Found
- Appropriate error message

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-014
**Test Case Name:** Invalid HTTP Method  
**Priority:** Low  
**Test Type:** Error Handling  
**Module:** API

### Preconditions:
- Valid access token

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to DELETE
3. Enter endpoint: `/api/users` (which doesn't support DELETE)
4. Add Authorization header: `Bearer {access_token}`
5. Send request

### Expected Result:
- Status code: 405 Method Not Allowed
- Appropriate error message

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-015
**Test Case Name:** Malformed JSON Request  
**Priority:** Medium  
**Test Type:** Error Handling  
**Module:** API

### Preconditions:
- Valid access token

### Test Steps:
1. Open Postman or API client
2. Set HTTP method to POST
3. Enter endpoint: `/api/users`
4. Add Authorization header: `Bearer {access_token}`
5. Add malformed JSON in request body:
   ```
   {
     "username": "test",
     "email": invalid json
   }
   ```
6. Send request

### Expected Result:
- Status code: 400 Bad Request
- Error message indicating malformed JSON

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Web Application Test Cases

## Test Case ID: TC-WEB-001
**Test Case Name:** User Registration - Valid Data  
**Priority:** High  
**Test Type:** Functional  
**Module:** Registration

### Preconditions:
- Web application is accessible
- Registration page is available

### Test Steps:
1. Navigate to registration page
2. Fill in all required fields:
   - Username: `newuser`
   - Email: `newuser@example.com`
   - Password: `SecurePass123!`
   - Confirm Password: `SecurePass123!`
   - First Name: `New`
   - Last Name: `User`
3. Click Submit button

### Expected Result:
- User is successfully registered
- Success message is displayed
- User is redirected to login page or dashboard

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-WEB-002
**Test Case Name:** User Registration - Form Validation  
**Priority:** High  
**Test Type:** Validation  
**Module:** Registration

### Preconditions:
- Web application is accessible
- Registration page is available

### Test Steps:
1. Navigate to registration page
2. Leave all fields empty
3. Click Submit button

### Expected Result:
- Form validation errors are displayed
- User is not registered
- Error messages indicate required fields

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-WEB-003
**Test Case Name:** User Login - Valid Credentials  
**Priority:** High  
**Test Type:** Functional  
**Module:** Login

### Preconditions:
- User account exists
- Login page is accessible

### Test Steps:
1. Navigate to login page
2. Enter valid username: `testuser`
3. Enter valid password: `testpassword123`
4. Click Login button

### Expected Result:
- User is successfully logged in
- User is redirected to dashboard/homepage
- User session is established

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Case ID: TC-WEB-004
**Test Case Name:** User Login - Invalid Credentials  
**Priority:** High  
**Test Type:** Negative  
**Module:** Login

### Preconditions:
- Login page is accessible

### Test Steps:
1. Navigate to login page
2. Enter username: `testuser`
3. Enter wrong password: `wrongpassword`
4. Click Login button

### Expected Result:
- Login fails
- Error message is displayed: "Invalid credentials"
- User remains on login page

### Actual Result:
- [ ] Pass
- [ ] Fail
- [ ] Blocked

### Notes:
_________________________

---

## Test Execution Summary

**Test Execution Date:** _______________  
**Test Executed By:** _______________  
**Environment:** _______________  
**Build Version:** _______________

### Summary Statistics:
- Total Test Cases: 19
- Passed: ___
- Failed: ___
- Blocked: ___
- Not Executed: ___

### Defects Found:
- Critical: ___
- High: ___
- Medium: ___
- Low: ___
