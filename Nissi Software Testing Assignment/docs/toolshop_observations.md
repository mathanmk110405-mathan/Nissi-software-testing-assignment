# TOOLSHOP WEBSITE EXPLORATORY TESTING

## 1. Project Information

**Project Name:** Nissi Engineering Solution – Software Testing Assessment

**Application:** Practice Software Testing – Toolshop

**Normal Website URL:** https://practicesoftwaretesting.com/

**Buggy Website URL:** https://with-bugs.practicesoftwaretesting.com/

**Application Type:** E-commerce Web Application

**Testing Type:** Manual Functional and Exploratory Testing

**Browser:** Google Chrome and Microsoft Edge (where applicable)

## 2. Application Overview

Toolshop is an online practice shopping application designed for software testing.

The application allows users to browse tools, search for products, view product details, manage shopping carts and proceed through checkout.

Two website environments were considered during testing:

- Normal Toolshop: Used for functional testing and UI automation.
- Buggy Toolshop: Used for exploratory testing and identifying application defects.

## 3. Homepage Observations

The homepage provides the following functionalities:

1. Website navigation.
2. Product catalogue.
3. Product search.
4. Product categories.
5. Product sorting and filtering.
6. User sign-in.
7. Shopping cart access.
8. Language selection.

**Observation:**

The homepage provides access to the main shopping functionalities.

## 4. Product Search Testing

Search functionality was evaluated to find products from the product catalogue.

### Test Scenarios

1. Search using a valid product name.
2. Search using another valid product name.
3. Search using a product name that does not exist.
4. Search with an empty input.
5. Search using uppercase letters.
6. Search using partial product names.

### Test Data

- Hammer
- Pliers
- xyz12345
- HAMMER

### Expected Behaviour

- Matching products should be displayed.
- Non-existing products should not display unrelated results.
- Empty search should be handled appropriately.
- Search should handle letter case consistently.

### Actual Results

The search scenarios were tested, and the observed results matched the expected behaviour.

**Status:** PASS

## 5. Product Details Testing

The product details page was evaluated for the following information and functionalities:

1. Product name.
2. Product image.
3. Product price.
4. Product description.
5. Product availability.
6. Quantity selection.
7. Add to Cart functionality.
8. Favourite functionality.

### Expected Behaviour

Product details should match the selected product from the catalogue.

### Actual Results

Product details matched the selected product from the catalogue.

**Status:** PASS

## 6. Shopping Cart Testing

The shopping cart module was evaluated to verify product selection and cart management functionality.

### Test Scenarios

1. Add one product to the cart.
2. Add multiple products.
3. Increase product quantity.
4. Decrease product quantity.
5. Remove a product.
6. Verify cart subtotal and total.
7. Refresh the page and verify cart persistence.

### Expected Behaviour

- Selected products should appear in the cart.
- Product quantities should be updated correctly.
- Total price should reflect the selected quantities.
- Removed products should no longer appear in the cart.

### Actual Results

During exploratory testing of the Buggy Toolshop application, the following issues were observed:

- Adding a product to the cart displayed an error warning.
- Product quantity could not be increased.
- Existing cart products could not be removed.

These issues were recorded separately in the bug report document.

**Status:** DEFECTS IDENTIFIED – Refer to BUG-001, BUG-002 and BUG-003 in `bug_reports.md`.

## 7. User Authentication Testing

The application provides user authentication functionality.

### Test Scenarios

1. Open the login page.
2. Submit valid login credentials.
3. Submit an invalid email address.
4. Submit an incorrect password.
5. Submit empty login fields.
6. Check logout functionality.

### Expected Behaviour

- Valid credentials should allow access.
- Invalid credentials should display an appropriate error.
- Required fields should be validated.
- Logout should terminate the authenticated session.

### Actual Results

Authentication scenarios were evaluated, and the observed results were recorded during testing.

**Status:** Refer to the actual execution results in the test case workbook.

## 8. Checkout Testing

The checkout process was considered for evaluating the application's order placement functionality.

### Test Scenarios

1. Proceed to checkout with products in the cart.
2. Verify required customer details.
3. Submit incomplete shipping details.
4. Verify available payment options.
5. Check order confirmation behaviour.

### Expected Behaviour

The application should validate required information and prevent incomplete or invalid checkout submissions.

No real payment will be performed.

### Actual Results

Checkout observations should be recorded based on the scenarios actually executed. No real payment was performed.

**Status:** Refer to the actual execution results in the test case workbook.

## 9. Testing Risks

1. Website availability issues.
2. Network connectivity problems.
3. Changes in website elements.
4. Shared test data affecting results.
5. Authentication session expiration.
6. Cart data persistence issues.
7. API response delays.

## 10. Testing Limitations

1. Testing was performed on publicly available practice websites.
2. No production customer information was used.
3. No real payments were performed.
4. Application behaviour may change due to website updates.

## 11. Testing Conclusion

The Toolshop application provides important e-commerce functionalities suitable for manual functional testing, exploratory testing and automation testing.

The main areas evaluated include:

- Product search.
- User authentication.
- Product details.
- Shopping cart.
- Checkout.

Exploratory testing of the Buggy Toolshop identified seven potential defects, which are documented separately in `bug_reports.md`.

Further automated execution and retesting are useful to validate application behaviour and verify any future fixes.