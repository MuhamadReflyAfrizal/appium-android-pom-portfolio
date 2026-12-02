from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CartPage(BasePage):
    REMOVE_ITEM_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Removes product from cart")
    EMPTY_CART_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/noItemTitleTV")
    PROCEED_CHECKOUT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Confirms products for checkout")
    PLUS_QTY_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Increase item quantity")
    ITEM_PRICE_TEXT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/priceTV")
    TOTAL_PRICE_TEXT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/totalPriceTV")

    def remove_item(self):
        self.click(self.REMOVE_ITEM_BUTTON)

    def is_cart_empty(self) -> bool:
        return self.is_visible(self.EMPTY_CART_TITLE)

    def increase_quantity(self):
        self.click(self.PLUS_QTY_BUTTON)

    def get_unit_price(self) -> float:
        raw = self.get_text(self.ITEM_PRICE_TEXT)
        return float(raw.replace("$", "").replace(",", ".").strip())

    def get_total_price(self) -> float:
        raw = self.get_text(self.TOTAL_PRICE_TEXT)
        return float(raw.replace("$", "").replace(",", ".").strip())

    def proceed_to_checkout(self):
        self.click(self.PROCEED_CHECKOUT_BUTTON)
