from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class SettingsPage(BasePage):
    ANY_TEXT = (AppiumBy.XPATH, "//android.widget.TextView[@text!='']")

    def is_settings_loaded(self):
        current_pkg = self.driver.current_package or ""
        return "settings" in current_pkg.lower() and self.is_displayed(self.ANY_TEXT)

    def get_visible_menu_titles(self):
        self.wait_for_visible(self.ANY_TEXT)
        elements = self.driver.find_elements(*self.ANY_TEXT)
        return [el.text.strip() for el in elements if el.text and el.text.strip()]

    def tap_menu_by_text(self, menu_label):
        locator = (AppiumBy.ANDROID_UIAUTOMATOR, f"new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().textContains('{menu_label}'))")
        self.click(locator)
