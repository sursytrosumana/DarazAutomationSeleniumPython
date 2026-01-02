# Web Automation Testing Framework

## Overview

This is a comprehensive web automation testing framework built using Python and Selenium. The system is designed to test the login functionality of the Daraz website (https://www.daraz.com.np) using a Page Object Model (POM) design pattern. The framework includes test data management, page object abstraction, and custom assertions.

## System Architecture

The automation framework follows a modular architecture with the following key components:

### 1. Directory Structure
```
├── data/               # Test data management
├── pages/              # Page Object Model classes
├── reports/            # Test execution reports
├── tests/              # Test case implementations
├── utils/              # Utility functions and helpers
├── run_tests.py        # Main test execution entry point
```

## Component Breakdown

### 1. Data Layer (`data/` directory)

#### `data/test_data.py`
This file contains test data for login functionality:

- **`TEST_USERS`**: A list of valid user credentials for testing successful login scenarios
- **`INVALID_USERS`**: A list of invalid credentials for testing failed login scenarios (empty fields, wrong credentials, etc.)

The separation of test data allows for easy maintenance and parameterized testing without modifying the test code.

### 2. Page Object Model (`pages/` directory)

#### `pages/base_page.py`
This is the foundational class that provides common web element interaction methods:

- **`__init__(driver)`**: Initializes the WebDriver and WebDriverWait
- **`find_element(locator)`**: Waits for an element to be present
- **`find_clickable_element(locator)`**: Waits for an element to be clickable
- **`find_visible_element(locator)`**: Waits for an element to be visible
- **`enter_text(locator, text)`**: Enters text into an input field after clearing it
- **`click_element(locator)`**: Clicks on a web element
- **`get_text(locator)`**: Retrieves text from a web element
- **`is_element_present(locator)`**: Checks if an element is present on the page

#### `pages/login_page.py`
This class implements the Page Object Model for the login page:

- **Locators**: Defines all web element locators as class attributes using XPATH strategy
  - `LOGIN_LINK`: The login link element
  - `USERNAME_INPUT`: Username/email input field
 - `PASSWORD_INPUT`: Password input field
  - `LOGIN_BUTTON`: Submit button
  - `FORGOT_PASSWORD`: Forgot password link
 - `SIGNUP_LINK`: Sign up link
  - `GOOGLE_LOGIN`: Google login option

- **Methods**:
  - `click_login_link()`: Clicks the login link
  - `enter_username(username)`: Enters username in the input field
  - `enter_password(password)`: Enters password in the input field
  - `click_login_button()`: Clicks the login button
  - `click_forgot_password()`: Clicks the forgot password link
  - `click_signup_link()`: Clicks the signup link
  - `click_google_login()`: Clicks the Google login option
  - `login(username, password)`: Performs complete login process with given credentials

The LoginPage class inherits from BasePage, leveraging all common element interaction methods.

### 3. Test Cases (`tests/` directory)

#### `tests/test_login.py`
This file contains the actual test implementations:

- **`TestLogin` Class**: Contains test methods for login functionality
- **`setup_method()`**: Initializes WebDriver and LoginPage instance for each test
- **`teardown_method()`**: Quits the WebDriver after each test
- **`test_valid_login(user_data)`**: Parameterized test that validates successful login with different valid credentials
- **`test_invalid_login(user_data)`**: Parameterized test that validates failed login with invalid credentials

**Key Features**:
- Uses pytest parametrization to run the same test with different data sets
- Uses custom assertions from utils.assertions module
- Implements proper setup and teardown for test isolation

### 4. Utilities (`utils/` directory)

#### `utils/test_runner.py`
Contains the WebDriver initialization logic:
- **`create_driver()`**: Creates and configures a Chrome WebDriver instance with appropriate options
- Handles chromedriver path detection in multiple common locations
- Includes Chrome options for better test execution stability

#### `utils/assertions.py`
Provides custom assertion methods:
- **`assert_equal(actual, expected)`**: Asserts that two values are equal
- **`assert_not_equal(actual, expected)`**: Asserts that two values are not equal
- **`assert_true(condition)`**: Asserts that a condition is true
- **`assert_false(condition)`**: Asserts that a condition is false
- **`assert_contains(text, substring)`**: Asserts that a substring is contained in text
- **`assert_not_contains(text, substring)`**: Asserts that a substring is not contained in text
- **`assert_element_present(element)`**: Asserts that an element is present
- **`assert_element_text(element, expected_text)`**: Asserts that an element's text matches expected text

#### `utils/simple_runner.py`
Provides a simplified test execution interface:
- **`run_tests(test_paths, output_file)`**: Runs tests with specified paths
- Integrates pytest execution
- Handles exit codes

### 5. Entry Point (`run_tests.py`)

The main execution script that:
- Calls the simple test runner
- Manages the overall test execution flow

### 6. Reports Directory

The `reports/` directory stores test execution results and reports.

## Automation Flow

### 1. Test Execution Initiation
The automation starts with running `run_tests.py`, which calls the `run_tests()` function from `utils/simple_runner.py`.

### 2. Test Discovery and Execution
- Pytest discovers test methods in the `tests/` directory
- For each test method, the `setup_method()` is executed to initialize WebDriver and LoginPage objects
- The test method executes its specific test logic

### 3. Page Interaction Flow
For login tests:
1. Navigate to the Daraz website
2. Click the login link
3. Enter username and password
4. Click the login button
5. Verify the expected outcome (successful login or failure)
## Key Design Patterns and Principles

### 1. Page Object Model (POM)
- Encapsulates web page elements and interactions in separate classes
- Promotes code reusability and maintainability
- Separates test logic from page-specific implementation

### 2. Base Page Pattern
- Provides common methods for all page objects
- Reduces code duplication
- Centralizes element interaction logic

### 3. Data-Driven Testing
- Test data is separated from test logic
- Enables parameterized testing with multiple data sets
- Facilitates easy test data maintenance

### 4. Custom Assertions
- Provides more descriptive failure messages
- Enhances test reliability
- Offers specialized assertion methods for web testing

## Benefits of This Framework

1. **Maintainability**: Clear separation of concerns makes it easy to update individual components
2. **Reusability**: Page objects can be reused across multiple tests
3. **Reliability**: Proper waits and error handling ensure stable test execution
4. **Scalability**: Modular design allows for easy addition of new test cases and pages
5. **Readability**: Clean, well-structured code is easy to understand and modify

## How to Run the Tests

### Prerequisites
- Python 3.x installed
- Selenium library installed (`pip install selenium pytest`)
- Chrome browser and ChromeDriver installed

### Execution
1. Navigate to the project directory
2. Run `python run_tests.py` to execute all tests

## Extending the Framework

### Adding New Test Cases
1. Create new test methods in appropriate test files
2. Use existing page objects or create new ones
3. Utilize test data from the `data/` directory

### Adding New Pages
1. Create a new page class in the `pages/` directory
2. Inherit from `BasePage` to get common methods
3. Define locators and page-specific methods
4. Use the new page in test cases

### Adding New Test Data
1. Add new data sets to appropriate files in the `data/` directory
2. Update test methods to use new data if needed
3. Ensure data follows the expected format

This comprehensive automation framework provides a solid foundation for web testing with clear separation of concerns and maintainable code structure.