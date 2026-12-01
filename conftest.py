from datetime import datetime
from pathlib import Path
import html
import pytest
from appium import webdriver
from config.capabilities import get_android_options

APPIUM_SERVER_URL = "http://127.0.0.1:4723"
DEMO_APP_PACKAGE = "com.saucelabs.mydemoapp.rn"
DEMO_APP_ACTIVITY = ".MainActivity"
LIVE_RESULTS = []
TOTAL_EXPECTED = 0


def _write_live_report(status_text, is_running=True):
    reports_dir = Path("reports")
    reports_dir.mkdir(parents=True, exist_ok=True)
    tpl_path = reports_dir / "dashboard_template.html"
    if not tpl_path.exists():
        return
    passed = sum(1 for r in LIVE_RESULTS if r["outcome"] == "PASSED")
    failed = sum(1 for r in LIVE_RESULTS if r["outcome"] == "FAILED")
    done = len(LIVE_RESULTS)
    total = max(TOTAL_EXPECTED, done, 1)
    pct = int((done / total) * 100) if TOTAL_EXPECTED else (100 if not is_running and done > 0 else 0)
    pass_rate = f"{int((passed / done) * 100)}%" if done > 0 else "-"

    row_list = []
    for idx, r in enumerate(LIVE_RESULTS, 1):
        is_pass = r["outcome"] == "PASSED"
        badge_cls = "badge-pass" if is_pass else "badge-fail"
        icon = "&#10003;" if is_pass else "&#10005;"
        short_name = html.escape(r["name"].split("::")[-1])
        suite_name = html.escape(r["name"].split("::")[0])
        dur = f"{r['duration']:.2f}s"
        row_list.append(f"<tr><td class='idx'>{idx}</td><td><div class='t-name'>{short_name}</div><div class='t-suite'>{suite_name}</div></td><td><span class='pill {badge_cls}'>{icon} {r['outcome']}</span></td><td class='dur'>{dur}</td></tr>")

    rows = "".join(row_list) or "<tr><td colspan='4' class='empty'>Menunggu eksekusi test case berjalan di perangkat...</td></tr>"
    dot_cls = "dot-run" if is_running else ("dot-fail" if failed > 0 else "dot-done")
    bar_color = "#ef4444" if failed > 0 else "#22c55e"
    refresh_tag = '<meta http-equiv="refresh" content="2">' if is_running else ""

    page = tpl_path.read_text(encoding="utf-8")
    replacements = {
        "{{REFRESH}}": refresh_tag,
        "{{STATUS}}": html.escape(status_text),
        "{{DOT_CLS}}": dot_cls,
        "{{UPDATED}}": datetime.now().strftime("%H:%M:%S"),
        "{{PROG_LABEL}}": f"{done}/{TOTAL_EXPECTED or done}",
        "{{PASSED}}": str(passed),
        "{{FAILED}}": str(failed),
        "{{PASS_RATE}}": pass_rate,
        "{{PCT}}": str(pct),
        "{{BAR_COLOR}}": bar_color,
        "{{ROWS}}": rows,
    }
    for k, v in replacements.items():
        page = page.replace(k, v)
    (reports_dir / "report.html").write_text(page, encoding="utf-8")


def pytest_collection_finish(session):
    global TOTAL_EXPECTED
    TOTAL_EXPECTED = len(session.items)
    LIVE_RESULTS.clear()
    _write_live_report(f"RUNNING (0/{TOTAL_EXPECTED})...", is_running=True)


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    passed = sum(1 for r in LIVE_RESULTS if r["outcome"] == "PASSED")
    total = len(LIVE_RESULTS)
    _write_live_report(f"COMPLETED ({passed}/{total} PASSED)", is_running=False)


def _launch_with_fallback(options, target_pkg):
    client = webdriver.Remote(APPIUM_SERVER_URL, options=options)
    if target_pkg not in (client.current_package or ""):
        client.activate_app(target_pkg)
    return client


@pytest.fixture
def driver():
    client = _launch_with_fallback(get_android_options(), "com.android.settings")
    yield client
    client.quit()


@pytest.fixture
def demo_driver():
    options = get_android_options(app_package=DEMO_APP_PACKAGE, app_activity=DEMO_APP_ACTIVITY, no_reset=False)
    client = _launch_with_fallback(options, DEMO_APP_PACKAGE)
    yield client
    client.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        if report.failed:
            drv = item.funcargs.get("demo_driver") or item.funcargs.get("driver")
            if drv is not None:
                screenshots_dir = Path("reports/screenshots")
                screenshots_dir.mkdir(parents=True, exist_ok=True)
                drv.save_screenshot(str(screenshots_dir / f"{item.name}.png"))
        status = "PASSED" if report.passed else "FAILED"
        LIVE_RESULTS.append({"name": item.nodeid, "outcome": status, "duration": report.duration})
        _write_live_report(f"RUNNING ({len(LIVE_RESULTS)}/{TOTAL_EXPECTED})...", is_running=True)
