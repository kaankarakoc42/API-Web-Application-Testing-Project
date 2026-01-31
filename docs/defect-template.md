# Defect Report Template

## Defect ID: DEF-XXX
**Date Reported:** _______________  
**Reported By:** _______________  
**Status:** [ ] New [ ] Assigned [ ] In Progress [ ] Fixed [ ] Verified [ ] Closed  
**Priority:** [ ] Critical [ ] High [ ] Medium [ ] Low  
**Severity:** [ ] Critical [ ] High [ ] Medium [ ] Low

---

## Summary
Brief one-line description of the defect

---

## Description
Detailed description of the defect

---

## Environment
- **Application Version:** _______________
- **Browser/Client:** _______________
- **Operating System:** _______________
- **Test Environment:** [ ] Dev [ ] Staging [ ] Production
- **API Endpoint:** _______________

---

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3
4. ...

---

## Expected Result
What should happen

---

## Actual Result
What actually happens

---

## Screenshots/Evidence
[Attach screenshots, logs, or other evidence]

---

## Impact
- **User Impact:** _______________
- **Business Impact:** _______________
- **Affected Users:** _______________

---

## Additional Information
Any additional notes, workarounds, or related information

---

## Defect History
| Date | Action | User | Notes |
|------|--------|------|-------|
|      |        |      |       |

---

## Example Defect Report

### Defect ID: DEF-001
**Date Reported:** 2024-01-15  
**Reported By:** Test Engineer  
**Status:** New  
**Priority:** High  
**Severity:** High

---

## Summary
Login API returns 500 error when username contains special characters

---

## Description
When attempting to login with a username containing special characters (e.g., "user@test"), the API returns a 500 Internal Server Error instead of a proper validation error.

---

## Environment
- **Application Version:** 1.0.0
- **Browser/Client:** Postman
- **Operating System:** Windows 10
- **Test Environment:** Development
- **API Endpoint:** POST /api/auth/login

---

## Steps to Reproduce
1. Open Postman
2. Set method to POST
3. Enter endpoint: `http://localhost:5000/api/auth/login`
4. Add request body:
   ```json
   {
     "username": "user@test",
     "password": "password123"
   }
   ```
5. Send request

---

## Expected Result
- Status code: 400 Bad Request
- Error message indicating invalid username format

---

## Actual Result
- Status code: 500 Internal Server Error
- Error message: "Internal server error"

---

## Screenshots/Evidence
```
POST /api/auth/login HTTP/1.1
Content-Type: application/json

{
  "username": "user@test",
  "password": "password123"
}

Response:
HTTP/1.1 500 Internal Server Error
{
  "error": "Internal server error"
}
```

---

## Impact
- **User Impact:** Users cannot login with certain username formats
- **Business Impact:** High - affects user authentication
- **Affected Users:** All users attempting to login with special characters in username

---

## Additional Information
This appears to be a database query issue where special characters are not properly escaped.

---

## Defect History
| Date | Action | User | Notes |
|------|--------|------|-------|
| 2024-01-15 | Created | Test Engineer | Initial report |
