from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    ADD_TO_CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Tap to add product to cart")
    CART_ICON = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartIV")

    def _is_add_btn_ready(self) -> bool:
        try:
            WebDriverWait(self.driver, 2).until(
                EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON)
            )
            return True
        except TimeoutException:
            return False

    def add_to_cart(self):
        if not self._is_add_btn_ready():
            self.scroll_down()
        self.click(self.ADD_TO_CART_BUTTON)

    def open_cart(self):
        self.click(self.CART_ICON)
