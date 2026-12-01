import os
from appium.options.android import UiAutomator2Options


def get_android_options(udid=None, app_package="com.android.settings", app_activity=".Settings", no_reset=True):
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.udid = udid or os.getenv("ANDROID_UDID", "GQOJ5P7PQ4VSIRCE")
    options.app_package = app_package
    options.app_activity = app_activity
    options.app_wait_activity = "*"
    options.force_app_launch = True
    options.no_reset = no_reset
    options.new_command_timeout = 120
    return options
