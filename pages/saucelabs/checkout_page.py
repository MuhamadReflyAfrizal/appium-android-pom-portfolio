from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FULL_NAME_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameET")
    ADDRESS_1_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address1ET")
    CITY_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cityET")
    ZIP_CODE_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/zipET")
    COUNTRY_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/countryET")
    TO_PAYMENT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Saves user info for checkout")

    FULL_NAME_ERROR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/fullNameErrorTV")
    ADDRESS_ERROR = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/address1ErrorTV")

    CARD_NAME_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")
    CARD_NUMBER_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cardNumberET")
    EXPIRATION_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/expirationDateET")
    SECURITY_CODE_INPUT = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/securityCodeET")
    REVIEW_ORDER_BUTTON = (
        AppiumBy.ACCESSIBILITY_ID,
        "Saves payment info and launches screen to review checkout data",
    )

    PLACE_ORDER_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Completes the process of checkout")
    COMPLETE_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/completeTV")

    def fill_shipping_address(self, name: str, address: str, city: str, zip_code: str, country: str):
        self.send_keys(self.FULL_NAME_INPUT, name)
        self.send_keys(self.ADDRESS_1_INPUT, address)
        self.scroll_down()
        self.send_keys(self.CITY_INPUT, city)
        self.send_keys(self.ZIP_CODE_INPUT, zip_code)
        self.send_keys(self.COUNTRY_INPUT, country)
        self.click(self.TO_PAYMENT_BUTTON)

    def submit_empty_shipping(self):
        self.scroll_down()
        self.click(self.TO_PAYMENT_BUTTON)

    def has_shipping_validation_errors(self) -> bool:
        return self.is_visible(self.FULL_NAME_ERROR) or self.is_visible(self.ADDRESS_ERROR)

    def fill_payment_and_review(self, card_name: str, card_num: str, exp: str, cvv: str):
        self.send_keys(self.CARD_NAME_INPUT, card_name)
        self.send_keys(self.CARD_NUMBER_INPUT, card_num)
        self.send_keys(self.EXPIRATION_INPUT, exp)
        self.send_keys(self.SECURITY_CODE_INPUT, cvv)
        self.scroll_down()
        self.click(self.REVIEW_ORDER_BUTTON)

    def place_order(self):
        self.scroll_down()
        self.click(self.PLACE_ORDER_BUTTON)

    def is_checkout_complete(self) -> bool:
        return self.is_visible(self.COMPLETE_TITLE)
