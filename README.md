# SauceDemo Automation Tests

Automated login tests for https://www.saucedemo.com/ using Python, Playwright, and Pytest.

## Prerequisites

- Python 3.10+
- Docker (optional)

## Installation

1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

## Running Tests

### Local
```bash
pytest
```

### Docker
1. Build the image:
   ```bash
   docker build -t saucedemo-tests .
   ```
2. Run the container:
   ```bash
   docker run saucedemo-tests
   ```

## Reports
To view Allure reports:
```bash
allure serve allure-results
```
