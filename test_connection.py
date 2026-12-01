from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

options = UiAutomator2Options()
options.platform_name = "Android"
options.automation_name = "UiAutomator2"
options.udid = "GQOJ5P7PQ4VSIRCE"  # Ganti sesuai output 'adb devices'
options.app_package = "com.android.settings"
options.app_activity = ".Settings"
options.no_reset = True

driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
print("Berhasil terhubung! Judul aktivitas:", driver.current_activity)
time.sleep(3)
driver.quit()