# API Testing Report

## 1. Project Details

**Project Name:** Nissi Engineering Solution – Software Testing Assessment  
**Application:** Expand Testing – Notes API  
**API Documentation:** https://practice.expandtesting.com/notes/api/api-docs/  
**Base URL:** https://practice.expandtesting.com/notes/api  
**Testing Tool:** Swagger UI  
**Testing Type:** Manual API Testing  
**Total Test Cases:** 10

## 2. Objective

The objective of API testing was to verify the functionality of the Notes API, including user registration, authentication, profile retrieval and CRUD operations. Testing also focused on validating HTTP response codes, response data and API behaviour.

## 3. Test Environment

- API Testing Platform: Swagger UI
- Browser: Google Chrome
- Operating System: Windows
- Application: Expand Testing Notes API
- Authentication: Token-based authentication using the `x-auth-token` header

## 4. API Test Execution Results

| Test ID | Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| API-001 | User Registration | 201 Created | 201 Created | PASS |
| API-002 | Valid User Login | 200 OK | 200 OK | PASS |
| API-003 | Invalid User Login | 401 Unauthorized | 401 Unauthorized | PASS |
| API-004 | Retrieve User Profile | 200 OK | 200 OK | PASS |
| API-005 | Create a Note | 200 OK | 200 OK | PASS |
| API-006 | Retrieve All Notes | 200 OK | 200 OK | PASS |
| API-007 | Retrieve Note by ID | 200 OK | 200 OK | PASS |
| API-008 | Update Note | 200 OK | 200 OK | PASS |
| API-009 | Update Note Completion Status | 200 OK | 200 OK | PASS |
| API-010 | Delete Note | 200 OK | 200 OK | PASS |

## 5. Additional Verification

| Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|
| Verify Deleted Note | 404 Not Found | 404 Not Found | PASS |

*Note: The deleted-note verification was performed as an additional check after the 10 main API test cases.*

## 6. Execution Summary

| Metric | Result |
|---|---:|
| Main Test Cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Blocked | 0 |
| Not Run | 0 |
| Pass Percentage | 100% |

## 7. Testing Observations

- User registration was successful with HTTP 201 Created.
- Valid user authentication was successful.
- Invalid login credentials were rejected with HTTP 401 Unauthorized.
- User profile retrieval was successful after authorization.
- Note creation and retrieval operations worked successfully.
- Note update and completion status operations were successful.
- Note deletion was successful.
- Retrieving the deleted note returned HTTP 404 Not Found, confirming that the note was deleted.

## 8. Conclusion

The manual API testing of the Expand Testing Notes API was completed successfully. All 10 main test cases passed based on the observed execution results.

An additional verification confirmed that a deleted note could no longer be retrieved. The API successfully handled user registration, authentication, profile retrieval and note management operations.