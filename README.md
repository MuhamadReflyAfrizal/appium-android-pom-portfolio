# Android Mobile QA Automation Portfolio (Appium + Python + Pytest)

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Appium](https://img.shields.io/badge/Appium-3.x-663399?logo=appium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Automation-0A9EDC?logo=pytest&logoColor=white)
![Platform](https://img.shields.io/badge/Android-Real%20Device-3DDC84?logo=android&logoColor=white)

End-to-end mobile test automation framework built with **Appium**, **UIAutomator2**, **Python**, and **pytest** using the **Page Object Model (POM)** design pattern. Executed on a real physical Android device with a custom real-time dark-mode HTML reporting dashboard.

## Live Execution Demo

https://github.com/MuhamadReflyAfrizal/appium-android-pom-portfolio/raw/main/demo/video_github_demo.mp4

## Key Highlights

- **Page Object Model (POM):** Clean separation between UI locators, page actions (`pages/`), device capabilities (`config/`), and test assertions (`tests/`).
- **Real Device Execution:** Verified directly on a physical Android 12 smartphone via ADB and UIAutomator2 (not limited to emulators).
- **Real-Time Dark-Mode Dashboard:** Custom `pytest` hooks in `conftest.py` dynamically update `reports/report.html` after every test case with live progress bars, pass rates, and execution times.
- **Automatic Failure Capture:** Captures device screenshots automatically to `reports/screenshots/` whenever a test assertion fails.

## Project Structure

```text
appium-android-pom-portfolio/
├── config/
│   └── capabilities.py          # Android UIAutomator2 & device options builder
├── pages/
│   ├── base_page.py             # Reusable explicit waits, click, input, and visibility helpers
│   ├── demo_catalog_page.py     # SauceLabs My Demo App catalog & cart interactions
│   ├── demo_login_page.py       # SauceLabs My Demo App authentication & error validation
│   └── settings_page.py         # Android System Settings page objects
├── tests/
│   ├── test_demo_login.py       # End-to-end login, locked user, and add-to-cart tests
│   └── test_settings_smoke.py   # Android System Settings launch & UI hierarchy smoke test
├── reports/
│   ├── dashboard_template.html  # Dark-mode live HTML report template
│   └── report.html              # Generated test execution report
├── conftest.py                  # Appium driver fixtures & live dashboard reporting hooks
├── requirements.txt             # Python dependencies
└── README.md
```

## Tech Stack & Test Environment

- **Automation Engine:** Appium 3 + UIAutomator2 Driver
- **Language & Runner:** Python 3.11 + `pytest`
- **Design Pattern:** Page Object Model (POM)
- **Target Device:** Real Physical Android Device (Vivo Y30i, Android 12, `720x1560`)
- **Apps Under Test:** SauceLabs My Demo App (`com.saucelabs.mydemoapp.rn`) & Android System Settings

## Test Scenarios Covered

1. **`test_valid_login_redirects_to_catalog`** — Logs in with valid credentials (`bob@example.com`) and verifies redirection to the product catalog.
2. **`test_locked_out_user_shows_error_message`** — Attempts login with a locked account (`alice@example.com`) and asserts the error banner message.
3. **`test_add_product_to_cart_updates_badge`** — Opens a product detail view, adds the item to the cart, and verifies the cart badge counter updates.
4. **`test_settings_home_screen_loads`** — Launches Android System Settings and validates core UI elements load properly.

## Quick Start

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/MuhamadReflyAfrizal/appium-android-pom-portfolio.git](https://github.com/MuhamadReflyAfrizal/appium-android-pom-portfolio.git)
   cd appium-android-pom-portfolio
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Connect your Android device & start Appium:**
   ```bash
   adb devices
   appium
   ```

5. **Run the test suite:**
   ```bash
   pytest -v
   ```
   Open `reports/report.html` in any browser to view the live execution dashboard.