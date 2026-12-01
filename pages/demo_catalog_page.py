from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class DemoCatalogPage(BasePage):
    PRODUCTS_HEADER = (AppiumBy.ACCESSIBILITY_ID, "products screen")
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "open menu")
    LOGIN_MENU_ITEM = (AppiumBy.ACCESSIBILITY_ID, "menu item log in")
    FIRST_PRODUCT_ITEM = (
        AppiumBy.XPATH,
        '(//android.view.ViewGroup[@content-desc="store item"])[1]',
    )
    ADD_TO_CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Add To Cart button")
    CART_BADGE = (AppiumBy.ACCESSIBILITY_ID, "cart badge")

    def is_catalog_displayed(self) -> bool:
        return self.is_displayed(self.PRODUCTS_HEADER)

    def open_login_screen(self) -> None:
        self.click(self.MENU_BUTTON)
        self.click(self.LOGIN_MENU_ITEM)

    def add_first_product_to_cart(self) -> None:
        self.click(self.FIRST_PRODUCT_ITEM)
        self.click(self.ADD_TO_CART_BUTTON)

    def is_cart_badge_visible(self) -> bool:
        return self.is_displayed(self.CART_BADGE)