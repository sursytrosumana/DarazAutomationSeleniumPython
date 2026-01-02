# Import the pytest module to enable running tests
import pytest

def run_tests(test_paths="tests/"):
    """
    Simple test runner function that executes pytest tests
    :param test_paths: Test file path or paths to run, defaults to running all tests in tests/ directory
    """
    # test_paths can be:
    # 1. A single string path like "tests/" (runs all tests in the tests directory)
    # 2. A single string path like "tests/test_login.py" (runs tests in a specific file)
    # 3. A single string path like "tests/test_login.py::TestLogin::test_valid_login" (runs a specific test method)
    # 4. A list of paths like ["tests/test_login.py", "tests/other_test.py"] (runs tests from multiple files)
    #
    # When pytest.main() is called with a path:
    # - It discovers all test files in that location based on pytest's discovery rules
    # - Test files are typically named with "test_" prefix or "_test" suffix
    # - It runs all discovered tests and reports the results
    # - The function waits for all tests to complete before returning
    exit_code = pytest.main([test_paths])
    
    # Return the exit code so calling code can determine if tests passed or failed
    return exit_code
    
    # Return the exit code so calling code can determine if tests passed or failed
    return exit_code

# This condition ensures the following code runs only when this script is executed directly
# It doesn't run when the file is imported as a module in other code
if __name__ == "__main__":
    # Run all tests in the tests directory when the script is executed directly
    run_tests()