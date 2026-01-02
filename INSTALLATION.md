# Installation Guide

## Prerequisites

Before running the tests, you need to install the following:

### 1. Python Dependencies

Install the required Python packages:

```bash
pip install pytest selenium
```

### 2. ChromeDriver

Make sure you have ChromeDriver installed and available in your PATH. You can install it using:

- **macOS**: `brew install chromedriver`
- **Windows**: Download from https://chromedriver.chromium.org/ and add to PATH
- **Linux**: `sudo apt-get install chromium-chromedriver`

## Running the Tests

After installing the dependencies, you can run the tests using:

```bash
python run_tests.py
```

This will execute all tests in the `tests/` directory.

## Alternative Execution Methods

### Run tests directly with pytest

```bash
pytest tests/
```

### Run specific tests

To run a specific test file:

```bash
python -c "from utils.simple_runner import run_tests; run_tests('tests/test_login.py')"
```

Or directly with pytest:

```bash
pytest tests/test_login.py
```

## Troubleshooting

### ChromeDriver not found error

If ChromeDriver is not found, ensure it's installed and available in your PATH. You can also modify the `utils/test_runner.py` file to specify the exact path to your ChromeDriver.