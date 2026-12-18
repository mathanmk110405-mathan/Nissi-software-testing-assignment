# Requirement Analysis – Software Testing Assignment

## 1. Introduction

This document describes the requirement analysis performed as part of the Software Testing Assignment for Nissi Engineering Solution Pvt. Ltd.

The objective is to understand the functionality of the selected web applications, identify important test scenarios, and prepare test cases to verify the application's behavior.

## 2. Applications Under Test

The following applications were selected for testing:

1. Practice Software Testing – https://practicesoftwaretesting.com/
2. Expand Testing – https://practice.expandtesting.com/
3. Toolshop with Bugs – https://with-bugs.practicesoftwaretesting.com/

## 3. Objectives

- Understand the main features of the applications.
- Identify functional and usability requirements.
- Prepare at least 20 test cases.
- Perform manual testing.
- Conduct exploratory testing and identify defects.
- Perform API testing using Postman and Python.
- Automate UI test scenarios using Selenium and Pytest.
- Document test results and bug reports.

## 4. Functional Requirements

### 4.1 User Registration and Login
- Users should be able to register with valid details.
- Users should be able to log in using valid credentials.
- The application should display appropriate validation messages for invalid inputs.

### 4.2 Product Search
- Users should be able to search for products.
- Search results should display relevant products.
- Appropriate behavior should be shown when no products match the search.

### 4.3 Product Details
- Users should be able to view product information.
- Product details should include relevant information such as name, price, and description.

### 4.4 Shopping Cart
- Users should be able to add products to the cart.
- Users should be able to update product quantities.
- Users should be able to remove products from the cart.
- The cart should display the correct product details and total price.

### 4.5 Contact Form
- Users should be able to enter contact information.
- Required fields should be validated.
- The application should display appropriate success or error messages.

### 4.6 Notes API
- Users should be able to register and log in through the API.
- Authenticated users should be able to create and retrieve notes.
- Users should be able to update and delete notes.
- The API should return appropriate HTTP status codes and validation messages.

## 5. Non-Functional Requirements

- **Usability:** The application should be easy to navigate.
- **Performance:** Pages and API requests should respond within a reasonable time.
- **Reliability:** The application should handle valid and invalid inputs correctly.
- **Security:** Protected API endpoints should require valid authentication.
- **Compatibility:** The application should work correctly in a supported web browser.
- **Validation:** Mandatory fields should display appropriate error messages.

## 6. Testing Scope

### In Scope
- Functional testing
- UI testing
- Positive and negative testing
- Exploratory testing
- API testing
- Selenium automation
- Python Pytest automation
- Postman API testing

### Out of Scope
- Load and stress testing
- Security penetration testing
- Production database testing
- Real payment processing

## 7. Testing Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | API automation |
| Pytest | Test execution framework |
| Requests | API requests |
| Selenium WebDriver | UI automation |
| Postman | Manual API testing |
| Swagger | API exploration |
| Excel | Test case documentation |
| HTML Reports | Test execution reporting |
| Git and GitHub | Version control and project submission |

## 8. Test Approach

The following testing approach was followed:

1. Analyze the application requirements.
2. Identify test scenarios.
3. Prepare test cases with expected results.
4. Execute manual test cases.
5. Perform exploratory testing.
6. Record identified defects.
7. Test API endpoints using Postman and Python.
8. Automate UI scenarios using Selenium.
9. Generate execution reports and document results.

## 9. Entry Criteria

- Application URLs are accessible.
- Testing environment is available.
- Test data and valid credentials are prepared.
- Required tools and dependencies are installed.

## 10. Exit Criteria

- Planned test cases have been executed.
- Automation results have been recorded.
- Identified defects have been documented.
- Test reports and supporting screenshots are prepared.
- Project documentation is ready for submission.

## 11. Conclusion

Requirement analysis helped identify the major application functionalities and define the testing scope. The identified requirements were used to prepare test cases and perform manual, exploratory, API, and UI automation testing.