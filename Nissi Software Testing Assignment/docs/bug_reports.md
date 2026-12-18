# BUG REPORTS – BUGGY TOOLSHOP

## BUG-001: Add to Cart Functionality Displays an Error

**Application:** Buggy Toolshop

**Module:** Shopping Cart

**Severity:** High

**Priority:** High

**Steps to Reproduce:**
1. Open the Buggy Toolshop website.
2. Select any available product.
3. Click the Add to Cart button.
4. Observe the message displayed.

**Expected Result:**
The selected product should be added to the shopping cart successfully.

**Actual Result:**
An error warning message similar to "Oops, something went wrong" is displayed, and the product is not added successfully.

**Evidence:** screenshots/bugs/BUG-001_add_to_cart_error.png

**Status:** Open

---

## BUG-002: Cart Quantity Cannot Be Increased

**Application:** Buggy Toolshop

**Module:** Shopping Cart

**Severity:** High

**Priority:** Medium

**Steps to Reproduce:**
1. Open the shopping cart.
2. Select a product already present in the cart.
3. Click the quantity increase button.
4. Observe the displayed quantity.

**Expected Result:**
The product quantity should increase when the user clicks the increase button.

**Actual Result:**
The product quantity cannot be increased.

**Evidence:** screenshots/bugs/BUG-002_quantity_increase.png

**Status:** Open

---

## BUG-003: Existing Cart Product Cannot Be Removed

**Application:** Buggy Toolshop

**Module:** Shopping Cart

**Severity:** High

**Priority:** High

**Steps to Reproduce:**
1. Open the Buggy Toolshop website.
2. Navigate to the shopping cart.
3. Identify an existing product.
4. Click the Remove button.
5. Observe whether the product disappears.

**Expected Result:**
The selected product should be removed from the shopping cart.

**Actual Result:**
The existing product cannot be removed from the cart.

**Evidence:** screenshots/bugs/BUG-003_remove_cart_product.png

**Status:** Open

---

## BUG-004: Home Navigation Opens the Contact Page

**Application:** Buggy Toolshop

**Module:** Navigation

**Severity:** Medium

**Priority:** High

**Steps to Reproduce:**
1. Open the Buggy Toolshop website.
2. Click the Home navigation button.
3. Observe the page displayed and its URL.

**Expected Result:**
The Home button should navigate to the homepage.

**Actual Result:**
The Contact page is displayed instead of the homepage.

**Evidence:** screenshots/bugs/BUG-004_home_navigation.png

**Status:** Open

---

## BUG-005: Product Names Are Not Properly Aligned

**Application:** Buggy Toolshop

**Module:** Product Listing / User Interface

**Severity:** Low

**Priority:** Low

**Steps to Reproduce:**
1. Open the Buggy Toolshop homepage.
2. Navigate to the product listing.
3. Observe the alignment of product names.
4. Compare the alignment across product cards.

**Expected Result:**
Product names should be displayed with consistent and proper alignment.

**Actual Result:**
Some product names are displayed with inconsistent alignment.

**Evidence:** screenshots/bugs/BUG-005_product_alignment.png

**Status:** Open

---

## BUG-006: Contact Navigation Label Contains a Spelling Error

**Application:** Buggy Toolshop

**Module:** Navigation / User Interface

**Severity:** Low

**Priority:** Low

**Steps to Reproduce:**
1. Open the Buggy Toolshop website.
2. Observe the navigation menu.
3. Check the spelling of the Contact label.

**Expected Result:**
The navigation label should display "Contact".

**Actual Result:**
The label is displayed as "Contakt".

**Evidence:** screenshots/bugs/BUG-006_contact_spelling.png

**Status:** Open

---

## BUG-007: Country and State Fields Display Mismatched Options During Registration

**Application:** Buggy Toolshop

**Module:** User Registration

**Severity:** Medium

**Priority:** High

**Steps to Reproduce:**
1. Open the Buggy Toolshop website.
2. Navigate to the Registration page.
3. Locate the Country and State fields.
4. Click the State dropdown.
5. Observe the available options.
6. Compare the displayed options with the Country field.

**Expected Result:**
The Country field should display country names, and the State field should display states relevant to the selected country.

**Actual Result:**
The Country and State fields appear to be mismatched. The State dropdown displays country names instead of state names. The form also displays validation messages such as "State is required" and "Country is required."

**Evidence:** screenshots/bugs/BUG-007_country_state_mismatch.png

**Status:** Open

## Overall Defect Summary

Total defects identified: 7

| Bug ID | Defect | Severity | Priority |
|---|---|---|---|
| BUG-001 | Add to Cart Functionality Error | High | High |
| BUG-002 | Cart Quantity Cannot Be Increased | High | Medium |
| BUG-003 | Cart Product Cannot Be Removed | High | High |
| BUG-004 | Home Navigation Opens Contact Page | Medium | High |
| BUG-005 | Product Names Are Not Properly Aligned | Low | Low |
| BUG-006 | Contact Navigation Spelling Error | Low | Low |
| BUG-007 | Country and State Dropdown Mismatch | Medium | High |

## Release Recommendation

The cart-related issues should be investigated and fixed before release because they affect important shopping functionality.

The navigation and registration dropdown issues should also be corrected to ensure proper application behaviour.

The product alignment and spelling issues should be addressed as user interface improvements.

All reported defects should be retested after fixes before release approval.
