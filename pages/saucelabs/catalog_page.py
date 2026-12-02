from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CatalogPage(BasePage):
    CATALOG_TITLE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/productTV")
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "View menu")
    LOGIN_MENU_ITEM = (AppiumBy.XPATH, "//*[@text='Log In']")
    SORT_BUTTON = (
        AppiumBy.ACCESSIBILITY_ID,
        "Shows current sorting order and displays available sorting options",
    )
    SORT_PRICE_ASC = (AppiumBy.XPATH, "//*[@text='Price - Ascending']")
    FIRST_PRODUCT_IMAGE = (
        AppiumBy.XPATH,
        "(//android.widget.ImageView[@content-desc='Product Image'])[1]",
    )
    FIRST_PRODUCT_PRICE = (
        AppiumBy.XPATH,
        "(//android.widget.TextView[@resource-id='com.saucelabs.mydemoapp.android:id/priceTV'])[1]",
    )
    CART_BADGE = (AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/cartTV")

    def is_loaded(self) -> bool:
        return self.is_visible(self.CATALOG_TITLE)

    def open_login_from_menu(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGIN_MENU_ITEM)

    def sort_by_price_ascending(self):
        self.click(self.SORT_BUTTON)
        self.click(self.SORT_PRICE_ASC)

    def get_first_product_price(self) -> float:
        raw = self.get_text(self.FIRST_PRODUCT_PRICE)
        return float(raw.replace("$", "").replace(",", ".").strip())

    def select_first_product(self):
        self.click(self.FIRST_PRODUCT_IMAGE)

    def get_cart_count(self) -> int:
        return int(self.get_text(self.CART_BADGE).strip())

    def select_bottom_product(self):
        screen_h = self.driver.get_window_size()["height"]
        min_y = int(screen_h * 0.20)
        max_y = int(screen_h * 0.80)
        images = self.driver.find_elements(
            AppiumBy.XPATH,
            "//android.widget.ImageView[@content-desc='Product Image']",
        )
        safe_images = []
        for img in images:
            rect = img.rect
            center_y = rect["y"] + (rect["height"] // 2)
            if min_y <= center_y <= max_y:
                safe_images.append(img)
        if safe_images:
            safe_images[-1].click()
        else:
            self.select_first_product()
