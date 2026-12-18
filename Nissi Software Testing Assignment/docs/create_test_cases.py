
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

# Create workbook
workbook = Workbook()
sheet = workbook.active
sheet.title = "Test Cases"

# Column headings
headers = [
    "Test Case ID",
    "Website",
    "Module",
    "Test Scenario",
    "Test Type",
    "Preconditions",
    "Test Steps",
    "Test Data",
    "Expected Result",
    "Actual Result",
    "Status"
]

sheet.append(headers)

# Test cases
test_cases = [
    ["TC001", "Toolshop", "Search", "Search valid product", "Positive",
     "Homepage accessible", "Enter Hammer and click Search", "Hammer",
     "Matching products should appear", "", "Not Run"],

    ["TC002", "Toolshop", "Search", "Search another valid product", "Positive",
     "Homepage accessible", "Enter Pliers and click Search", "Pliers",
     "Matching products should appear", "", "Not Run"],

    ["TC003", "Toolshop", "Search", "Search unavailable product", "Negative",
     "Homepage accessible", "Search for xyz12345", "xyz12345",
     "No matching products should be displayed", "", "Not Run"],

    ["TC004", "Toolshop", "Search", "Search with empty input", "Negative",
     "Homepage accessible", "Leave search empty and submit",
     "Empty input", "Application should handle empty search appropriately", "", "Not Run"],

    ["TC005", "Toolshop", "Search", "Search using uppercase letters", "Boundary",
     "Homepage accessible", "Search for HAMMER", "HAMMER",
     "Search should handle letter case consistently", "", "Not Run"],

    ["TC006", "Toolshop", "Search", "Search using partial product name", "Edge",
     "Homepage accessible", "Enter a partial product name", "Ham",
     "Relevant matching products should appear", "", "Not Run"],

    ["TC007", "Toolshop", "Product", "Open product details", "Positive",
     "Product listing available", "Click a product",
     "Available product", "Correct product details should appear", "", "Not Run"],

    ["TC008", "Toolshop", "Product", "Verify product price", "Positive",
     "Product details available", "Check displayed product price",
     "Available product", "Product price should be displayed correctly", "", "Not Run"],

    ["TC009", "Toolshop", "Cart", "Add one product to cart", "Positive",
     "Product available", "Click Add to Cart",
     "Quantity 1", "Product should be added to cart", "", "Not Run"],

    ["TC010", "Toolshop", "Cart", "Add multiple products", "Positive",
     "Product listing available", "Add two different products",
     "Two products", "Both products should appear in cart", "", "Not Run"],

    ["TC011", "Toolshop", "Cart", "Increase product quantity", "Positive",
     "Product already in cart", "Increase quantity by one",
     "Quantity 2", "Cart quantity should increase to 2", "", "Not Run"],

    ["TC012", "Toolshop", "Cart", "Decrease product quantity", "Positive",
     "Product quantity is 2", "Decrease quantity by one",
     "Quantity 1", "Cart quantity should decrease to 1", "", "Not Run"],

    ["TC013", "Toolshop", "Cart", "Remove product from cart", "Positive",
     "Product already in cart", "Click Remove",
     "Existing product", "Product should be removed from cart", "", "Not Run"],

    ["TC014", "Toolshop", "Cart", "Verify cart total", "Positive",
     "Product available in cart", "Compare quantity and unit price with total",
     "Quantity 2", "Total should equal quantity multiplied by unit price", "", "Not Run"],

    ["TC015", "Toolshop", "Cart", "Check empty cart", "Negative",
     "Cart is empty", "Open shopping cart",
     "No products", "Empty cart message or appropriate empty state should appear", "", "Not Run"],

    ["TC016", "Toolshop", "Login", "Login with invalid credentials", "Negative",
     "Login page accessible", "Enter invalid email and password",
     "Invalid credentials", "Login should be rejected", "", "Not Run"],

    ["TC017", "Toolshop", "Login", "Submit empty login form", "Negative",
     "Login page accessible", "Leave both fields empty and submit",
     "Empty fields", "Required field validation should appear", "", "Not Run"],

    ["TC018", "Expand Testing", "Login", "Login with valid credentials", "Positive",
     "Valid practice account available", "Enter valid credentials and submit",
     "Valid test credentials", "User should log in successfully", "", "Not Run"],

    ["TC019", "Expand Testing", "Login", "Login with invalid credentials", "Negative",
     "Login page accessible", "Enter incorrect credentials and submit",
     "Invalid credentials", "Login should fail with an appropriate error", "", "Not Run"],

    ["TC020", "Expand Testing", "Forms", "Submit form with missing required fields", "Boundary",
     "Practice form accessible", "Leave required fields empty and submit",
     "Empty fields", "Required field validation should be displayed", "", "Not Run"]
]

for case in test_cases:
    sheet.append(case)

# Format header
header_fill = PatternFill(
    start_color="1F4E78",
    end_color="1F4E78",
    fill_type="solid"
)

for cell in sheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center")

# Set column widths
widths = [15, 18, 16, 34, 14, 30, 42, 24, 48, 42, 15]

for index, width in enumerate(widths, start=1):
    sheet.column_dimensions[
        sheet.cell(row=1, column=index).column_letter
    ].width = width

# Wrap text
for row in sheet.iter_rows(min_row=2):
    for cell in row:
        cell.alignment = Alignment(
            vertical="top",
            wrap_text=True
        )

# Freeze heading row
sheet.freeze_panes = "A2"

# Add filters
sheet.auto_filter.ref = sheet.dimensions

# Save workbook
workbook.save("test_cases.xlsx")

print("Successfully created test_cases.xlsx")
print("Total test cases:", len(test_cases))
