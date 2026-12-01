from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class DemoLoginPage(BasePage):
    USERNAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Username input field")
    PASSWORD_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Password input field")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Login button")
    ERROR_MESSAGE_BOX = (AppiumBy.ACCESSIBILITY_ID, "generic-error-message")
    ERROR_MESSAGE_TEXT = (
        AppiumBy.XPATH,
        '//android.view.ViewGroup[@content-desc="generic-error-message"]/android.widget.TextView',
    )

    def login(self, username: str, password: str) -> None:
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def is_error_displayed(self) -> bool:
        return self.is_displayed(self.ERROR_MESSAGE_BOX)

    def get_error_text(self) -> str:
        return self.get_text(self.ERROR_MESSAGE_TEXT)