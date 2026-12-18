# Software Testing Assessment
## Nissi Engineering Solution Pvt. Ltd.

## 1. Project Overview

This project was completed as part of the Software Testing Assessment for Nissi Engineering Solution Pvt. Ltd.

The project focuses on manual testing, exploratory testing, API testing, UI automation and test documentation using Python, Pytest, Selenium and Postman.

## 2. Applications Tested

| Application | Purpose |
|---|---|
| Practice Software Testing Toolshop | Functional testing and Selenium UI automation |
| Buggy Toolshop | Exploratory testing and defect identification |
| Expand Testing Notes API | Manual and automated API testing |

### Application URLs

- Normal Toolshop: https://practicesoftwaretesting.com/
- Buggy Toolshop: https://with-bugs.practicesoftwaretesting.com/
- Expand Testing Notes API: https://practice.expandtesting.com/notes/api/api-docs/

## 3. Testing Activities

### Manual Functional Testing
- Prepared and executed 20 test cases.
- Tested product search, product details, shopping cart and login functionalities.
- Recorded actual results and execution status in Excel.

### Exploratory Testing
- Explored the Buggy Toolshop application.
- Identified and documented 7 potential defects.
- Recorded reproduction steps, expected results, actual results, severity and priority.

### API Testing
- Tested user registration and login.
- Tested user profile retrieval.
- Tested note creation, retrieval, updating and deletion.
- Validated HTTP response codes and API responses.

### API Automation
- Used Python, Requests and Pytest.
- Automated 10 API test scenarios.
- Generated an HTML execution report.

### UI Automation
- Used Selenium WebDriver with Python and Pytest.
- Created and executed 10 UI automation tests.
- Generated an HTML execution report.

### Postman Testing
- Created a collection containing 10 API requests.
- Tested registration, login, profile retrieval and note CRUD operations.
- Exported the Postman collection as a JSON file.

## 4. Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Python | Test automation |
| Pytest | Test execution framework |
| Requests | API automation |
| Selenium WebDriver | UI automation |
| Postman | Manual API testing |
| Swagger UI | API exploration |
| Microsoft Excel | Test case documentation |
| HTML | Automation reports |
| Git | Version control |
| GitHub | Project repository |

## 5. Project Structure

```text
Nissi_Software_Testing_Assignment/
│
├── api_tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_notes_api.py
│
├── selenium_tests/
│   ├── test_toolshop_ui.py
│   └── inspect_product.py
│
├── docs/
│   ├── requirements_analysis.md
│   ├── toolshop_observations.md
│   ├── bug_reports.md
│   ├── api_testing_report.md
│   ├── test_execution_results.md
│   ├── create_test_cases.py
│   └── test_cases.xlsx
│
├── postman/
│   └── Expand_Testing_Notes_API.json
│
├── screenshots/
│   ├── execution/
│   └── bugs/
│
├── reports/
│   ├── api_automation_report.html
│   └── selenium_automation_report.html
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 6. Test Execution Summary

| Testing Activity | Test Cases | Result |
|---|---:|---|
| Manual Functional Testing | 20 | 20 Passed |
| Python API Automation | 10 | 10 Passed |
| Selenium UI Automation | 10 | 10 Passed |
| Postman API Testing | 10 | 10 Main Requests Tested |
| Exploratory Testing | 7 Defects | Documented |

*Note: The Postman collection's deleted-note verification returned HTTP 404 as expected. The Selenium tests include element inspection and visibility checks; not all shopping cart interactions were automated.*

## 7. Bug Reports

A total of 7 potential defects were documented during exploratory testing of the Buggy Toolshop application.

The reported issues include:
- Add to Cart functionality error.
- Cart quantity increase issue.
- Cart product removal issue.
- Home navigation issue.
- Product name alignment issue.
- Contact navigation spelling error.
- Country and State dropdown mismatch.

Detailed bug reports and screenshots are available in the `docs/bug_reports.md` and `screenshots/bugs/` folders.

## 8. How to Run the Tests

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run API Automation Tests

```bash
pytest api_tests -v
```

### Generate API HTML Report

```bash
pytest api_tests -v --html=reports/api_automation_report.html --self-contained-html
```

### Run Selenium UI Automation Tests

```bash
pytest selenium_tests -v
```

### Generate Selenium HTML Report

```bash
pytest selenium_tests -v --html=reports/selenium_automation_report.html --self-contained-html
```

**Note:** API automation requires the `NOTES_API_EMAIL` and `NOTES_API_PASSWORD` environment variables to be configured with valid test account credentials. Do not publish real credentials or authentication tokens.

## 9. Conclusion

This project provided practical experience in manual functional testing, exploratory testing, API testing, and UI automation.

It demonstrates the use of Python, Pytest, Selenium, Requests and Postman for software testing, along with test case preparation, defect documentation and execution reporting.