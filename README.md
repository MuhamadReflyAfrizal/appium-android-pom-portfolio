# Android Mobile QA Automation Portfolio (Appium 2 + Python + Pytest + POM)

End-to-end mobile test automation framework built with **Appium 2 (UiAutomator2)**, **Python 3.11**, **Pytest**, and the **Page Object Model (POM)** design pattern—executed on a real physical Android device (**Vivo Y30i, Android 12, 720x1560**) with a custom **real-time auto-refreshing HTML dashboard**.

![Live Dashboard 100% Pass](docs/dashboard_100_pass.png)

## Key Engineering Highlights

* **Real Physical Hardware Execution:** Validated on a physical **Vivo Y30i** (`720x1560` viewport) rather than emulators, handling real-world mobile constraints such as virtual keyboard occlusion, sticky headers, and Funtouch OS gesture navigation zones.
* **Clean Page Object Model (POM):** Strictly separates UI locators and W3C touch gestures (`pages/`) from test assertions (`tests/`), making the suite easy to scale across client `.apk` builds.
* **Real-Time Live HTML Dashboard (`reports/report.html`):** Custom Pytest hooks (`pytest_collection_modifyitems`, `pytest_runtest_logstart`, `pytest_runtest_makereport`) render live execution progress (`PENDING` -> `RUNNING` -> `PASSED`/`FAILED`) with automatic Base64 failure screenshots.
* **Locale & Gesture Resilience:** Implements W3C `PointerInput` touch swipes, safe-zone viewport element filtering (`20%-80%` screen height), automatic keyboard dismissal, and locale-aware currency parsing (`.` and `,` decimal separators).

---

## Project Architecture

```text
appium-android-portfolio/
├── conftest.py                      # Appium driver fixtures & real-time HTML report hooks
├── dashboard_template.html          # Dark-mode live execution dashboard template
├── pytest.ini                       # Pytest configuration
├── requirements.txt                 # Python dependencies
├── pages/
│   ├── base_page.py                 # Explicit waits, safe keyboard hide, W3C scroll_down
│   ├── settings_page.py             # Android System Settings page interactions
│   └── saucelabs/
│       ├── catalog_page.py          # Product grid, sorting, safe-zone item selection
│       ├── login_page.py            # Authentication & locked-out error validation
│       ├── product_detail_page.py   # Product detail & add-to-cart flow
│       ├── cart_page.py             # Quantity updates, total calculation, item removal
│       └── checkout_page.py         # Shipping form validation, payment, order placement
├── tests/
│   ├── test_saucelabs_e2e.py        # 8 E2E e-commerce test scenarios
│   └── test_settings_smoke.py       # 4 Android system & viewport readiness tests
├── docs/                            # Portfolio screenshots for GitHub & Fiverr
└── reports/
    └── report.html                  # Auto-generated real-time test dashboard
```

---

## Test Suite Coverage (12 / 12 Passed — 100%)

### Suite A: SauceLabs My Demo App Android (`tests/test_saucelabs_e2e.py`)
| # | Test Case | Scenario & Validation | Status |
| :--- | :--- | :--- | :--- |
| 1 | `test_01_valid_user_login` | Authenticates valid user (`bod@example.com`) and verifies catalog redirect | PASSED |
| 2 | `test_02_locked_out_user_shows_error` | Verifies error banner for locked-out account (`alice@example.com`) | PASSED |
| 3 | `test_03_sort_products_by_price_ascending` | Sorts catalog by `Price - Ascending` and asserts lowest price order | PASSED |
| 4 | `test_04_add_and_remove_item_from_cart` | Adds product to cart, verifies badge count `1`, removes item, verifies empty state | PASSED |
| 5 | `test_05_complete_end_to_end_checkout` | Full purchase journey: Product -> Cart -> Login -> Shipping -> Payment -> Order Complete | PASSED |
| 6 | `test_06_checkout_shipping_form_validation` | Submits empty shipping form and asserts required-field validation errors | PASSED |
| 7 | `test_07_verify_cart_total_calculation` | Increments item quantity and asserts `unit_price * 2 == total_price` | PASSED |
| 8 | `test_08_scroll_catalog_and_open_bottom_product` | Scrolls catalog via W3C touch actions and opens bottom safe-zone product | PASSED |

### Suite B: Android System & Device Readiness (`tests/test_settings_smoke.py`)
| # | Test Case | Scenario & Validation | Status |
| :--- | :--- | :--- | :--- |
| 9 | `test_01_settings_home_screen_loads` | Launches `com.android.settings` in foreground and verifies menu titles | PASSED |
| 10 | `test_02_scroll_settings_menu_updates_viewport` | Performs W3C swipe gesture and verifies viewport content shifts | PASSED |
| 11 | `test_03_open_submenu_and_navigate_back` | Opens sub-menu screen and validates system `Back` navigation recovery | PASSED |
| 12 | `test_04_scroll_to_bottom_section` | Executes multi-scroll to bottom system section and verifies UI stability | PASSED |

---

## How to Run Locally

1. **Connect Android Device & Verify ADB:**
   ```bash
   adb devices
   ```
2. **Start Appium 2 Server:**
   ```bash
   appium
   ```
3. **Activate Virtual Environment & Execute All 12 Tests:**
   ```cmd
   venv\Scripts\activate.bat
   python -m pytest -v -p no:html
   ```
4. **View Live Dashboard:**
   Open `reports/report.html` in any browser to watch live execution updates and inspect test metrics.

---

**Author:** Muhamad Refly Afrizal — Mobile QA Automation Engineer (Appium • Python • Pytest)