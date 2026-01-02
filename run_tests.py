import pytest
from utils.simple_runner import run_tests

def main():
    """
    Main function to run tests with simplified execution
    """
    print("Starting test execution...")
    exit_code = run_tests()
    print(f"Test execution completed. Exit code: {exit_code}")

if __name__ == "__main__":
    main()

