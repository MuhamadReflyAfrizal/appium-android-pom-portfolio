import html
import os
from datetime import datetime
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(BASE_DIR, "dashboard_template.html")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
REPORT_PATH = os.path.join(REPORT_DIR, "report.html")

REPORT_STATE = {
    "is_running": True,
    "tests": {},
}


def _create_android_driver(app_package: str, app_activity: str, no_reset: bool = False):
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "Vivo Y30i"
    options.app_package = app_package
    options.app_activity = app_activity
    options.app_wait_activity = "*"
    options.no_reset = no_reset
    options.force_app_launch = True
    options.new_command_timeout = 120
    return webdriver.Remote("http://127.0.0.1:4723", options=options)


@pytest.fixture(scope="function")
def driver():
    # Fixture untuk tes Android System Settings
    drv = _create_android_driver(
        app_package="com.android.settings",
        app_activity=".Settings",
        no_reset=True,
    )
    yield drv
    drv.quit()


@pytest.fixture(scope="function")
def ecommerce_driver():
    # Fixture untuk tes SauceLabs My Demo App Android
    drv = _create_android_driver(
        app_package="com.saucelabs.mydemoapp.android",
        app_activity="com.saucelabs.mydemoapp.android.view.activities.SplashActivity",
        no_reset=False,
    )
    yield drv
    drv.quit()


@pytest.fixture(scope="function")
def demo_driver(ecommerce_driver):
    # Alias fixture agar tests/test_demo_login.py berjalan normal
    return ecommerce_driver


def _render_badge(status: str) -> str:
    if status == "PASSED":
        return "<span class='pill badge-pass'>PASSED</span>"
    if status == "FAILED":
        return "<span class='pill badge-fail'>FAILED</span>"
    if status == "RUNNING":
        return (
            "<span class='pill' style='background:rgba(245,158,11,0.15);"
            "color:#fbbf24;border:1px solid rgba(245,158,11,0.35);'>RUNNING</span>"
        )
    return (
        "<span class='pill' style='background:rgba(148,163,184,0.12);"
        "color:#94a3b8;border:1px solid rgba(148,163,184,0.25);'>PENDING</span>"
    )


def _write_realtime_report():
    os.makedirs(REPORT_DIR, exist_ok=True)
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as tpl_file:
        template_html = tpl_file.read()

    tests = list(REPORT_STATE["tests"].values())
    total = len(tests)
    passed = sum(1 for t in tests if t["status"] == "PASSED")
    failed = sum(1 for t in tests if t["status"] == "FAILED")
    completed = passed + failed

    pct = int((completed / total) * 100) if total else 0
    pass_rate = f"{int((passed / completed) * 100)}%" if completed else "0%"
    prog_label = f"{completed} / {total}"
    updated = datetime.now().strftime("%H:%M:%S")

    if REPORT_STATE["is_running"]:
        refresh_tag = "<meta http-equiv='refresh' content='1'>"
        dot_cls = "dot-run"
        status_text = "Running..."
        bar_color = "#ef4444" if failed > 0 else "#38bdf8"
    else:
        refresh_tag = "<meta http-equiv='refresh' content='1'>"
        dot_cls = "dot-fail" if failed > 0 else "dot-done"
        status_text = f"Completed ({failed} Failed)" if failed > 0 else "Completed"
        bar_color = "#ef4444" if failed > 0 else "#22c55e"

    if not tests:
        rows_html = "<tr><td colspan='4' class='empty'>Ready for test execution...</td></tr>"
    else:
        rows = []
        for idx, t in enumerate(tests, start=1):
            dur_str = (
                f"{t['duration']:.2f}s"
                if t["duration"] is not None
                else ("..." if t["status"] == "RUNNING" else "-")
            )
            extra_html = ""
            if t["error"]:
                extra_html += (
                    "<pre style='margin-top:6px;padding:6px 8px;background:#0b1120;"
                    "border:1px solid #7f1d1d;border-radius:6px;color:#fca5a5;"
                    f"font-size:10px;white-space:pre-wrap;'>{html.escape(t['error'])}</pre>"
                )
            if t["screenshot"]:
                extra_html += (
                    f"<img src='data:image/png;base64,{t['screenshot']}' "
                    "style='margin-top:6px;max-width:200px;border-radius:6px;"
                    "border:1px solid #334155;display:block;' alt='Failure Screenshot'/>"
                )

            rows.append(
                f"<tr>"
                f"<td class='idx'>{idx}</td>"
                f"<td>"
                f"<div class='t-name'>{html.escape(t['name'])}</div>"
                f"<div class='t-suite'>{html.escape(t['suite'])}{extra_html}</div>"
                f"</td>"
                f"<td>{_render_badge(t['status'])}</td>"
                f"<td class='dur'>{dur_str}</td>"
                f"</tr>"
            )
        rows_html = "\n".join(rows)

    replacements = {
        "{{REFRESH}}": refresh_tag,
        "{{UPDATED}}": updated,
        "{{DOT_CLS}}": dot_cls,
        "{{STATUS}}": status_text,
        "{{PROG_LABEL}}": prog_label,
        "{{PASSED}}": str(passed),
        "{{FAILED}}": str(failed),
        "{{PASS_RATE}}": pass_rate,
        "{{PCT}}": str(pct),
        "{{BAR_COLOR}}": bar_color,
        "{{ROWS}}": rows_html,
    }

    rendered = template_html
    for key, val in replacements.items():
        rendered = rendered.replace(key, val)

    tmp_path = REPORT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as out_file:
        out_file.write(rendered)
    os.replace(tmp_path, REPORT_PATH)


def pytest_collection_modifyitems(session, config, items):
    REPORT_STATE["is_running"] = True
    REPORT_STATE["tests"].clear()

    for item in items:
        parts = item.nodeid.split("::")
        REPORT_STATE["tests"][item.nodeid] = {
            "suite": parts[0],
            "name": parts[-1],
            "status": "PENDING",
            "duration": None,
            "error": "",
            "screenshot": "",
        }
    _write_realtime_report()


def pytest_runtest_logstart(nodeid, location):
    if nodeid in REPORT_STATE["tests"]:
        REPORT_STATE["tests"][nodeid]["status"] = "RUNNING"
        _write_realtime_report()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" or (report.when == "setup" and report.failed):
        entry = REPORT_STATE["tests"].get(item.nodeid)
        if entry is not None:
            entry["duration"] = report.duration
            if report.passed:
                entry["status"] = "PASSED"
            elif report.failed:
                entry["status"] = "FAILED"
                entry["error"] = str(report.longrepr)
                active_driver = (
                    item.funcargs.get("ecommerce_driver")
                    or item.funcargs.get("demo_driver")
                    or item.funcargs.get("driver")
                )
                if active_driver is not None:
                    try:
                        entry["screenshot"] = active_driver.get_screenshot_as_base64()
                    except Exception:
                        pass
            _write_realtime_report()


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    REPORT_STATE["is_running"] = False
    _write_realtime_report()
