# Android Mobile QA Automation Portfolio (Appium + Python + Pytest)

End-to-end mobile test automation suite built with **Appium 3**, **UIAutomator2**, **Python**, and **pytest** using the **Page Object Model (POM)** design pattern on a real physical Android device.

## Tech Stack
- **Automation Framework:** Appium 3 + UIAutomator2
- **Language & Test Runner:** Python 3.11 + pytest
- **Architecture:** Page Object Model (`config/`, `pages/`, `tests/`)
- **Reporting:** Real-time Dark-Mode HTML QA Dashboard (`reports/report.html`)

## Test Scenarios
- `tests/test_demo_login.py`: Valid user login, locked-out user validation, and add-to-cart badge verification on SauceLabs My Demo App.
- `tests/test_settings_smoke.py`: Android System Settings launch and UI hierarchy smoke test.

## How to Run
1. Start Appium server: `appium`
2. Activate virtual environment: `venv\Scripts\activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Execute tests: `pytest -v`
