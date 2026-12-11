# Login Page Tests

![Tests](https://github.com/martingrabski40-arch/login-page-tests/actions/workflows/tests.yml/badge.svg)

Automated UI tests for a login page, written in Python with **pytest** and **Playwright**.

The tests run against [the-internet.herokuapp.com/login](https://the-internet.herokuapp.com/login), a public practice site built for test automation.

## What is tested

| # | Test | Expected result |
|---|------|-----------------|
| 1 | Login with valid credentials | User sees "You logged into a secure area!" |
| 2 | Login with a wrong password | Error: "Your password is invalid!" |
| 3 | Login with a wrong username | Error: "Your username is invalid!" |
| 4 | Submit the form with empty fields | Error: "Your username is invalid!" |
| 5 | Log out after a successful login | User sees "You logged out of the secure area!" |

## Tech stack

- Python 3.12
- pytest
- Playwright (pytest-playwright)

## How to run

1. Clone the repository:
   ```
   git clone https://github.com/martingrabski40-arch/login-page-tests.git
   cd login-page-tests
   ```
2. Install dependencies:
   ```
   pip install pytest playwright pytest-playwright
   python -m playwright install
   ```
3. Run the tests:
   ```
   python -m pytest test_login.py
   ```
   To watch the browser while the tests run, add `--headed`:
   ```
   python -m pytest test_login.py --headed
   ```

## Result

All 5 tests pass.

## Next steps

- Add more negative test cases (special characters, very long input, SQL injection strings)
- Add screenshots on failure
- Add a GitHub Actions workflow to run the tests automatically

## Author

Martin, aspiring QA engineer, learning test automation with Python.
