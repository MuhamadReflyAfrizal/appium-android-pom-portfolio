from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class SettingsPage(BasePage):
    MENU_TITLES = (AppiumBy.ID, "android:id/title")

    def is_settings_loaded(self) -> bool:
        try:
            self.driver.activate_app("com.android.settings")
            WebDriverWait(self.driver, 10).until(
                lambda d: d.current_package == "com.android.settings"
            )
            return True
        except TimeoutException:
            return False

    def _get_title_elements(self):
        WebDriverWait(self.driver, 10).until(
            lambda d: len(d.find_elements(*self.MENU_TITLES)) > 0
            or len(d.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")) > 1
        )
        elements = self.driver.find_elements(*self.MENU_TITLES)
        if not elements:
            elements = self.driver.find_elements(AppiumBy.CLASS_NAME, "android.widget.TextView")
        return [el for el in elements if el.text and el.text.strip()]

    def get_visible_menu_titles(self) -> list[str]:
        return [el.text.strip() for el in self._get_title_elements()]

    def open_middle_menu_item(self) -> str:
        elements = self._get_title_elements()
        target_idx = 2 if len(elements) > 2 else 0
        target_name = elements[target_idx].text.strip()
        elements[target_idx].click()
        return target_name
