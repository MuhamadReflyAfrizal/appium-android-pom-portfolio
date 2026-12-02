from pages.saucelabs.catalog_page import CatalogPage
from pages.saucelabs.login_page import LoginPage
from pages.saucelabs.product_detail_page import ProductDetailPage
from pages.saucelabs.cart_page import CartPage
from pages.saucelabs.checkout_page import CheckoutPage


class TestSauceLabsEcommerce:

    def test_01_valid_user_login(self, ecommerce_driver):
        catalog = CatalogPage(ecommerce_driver)
        login = LoginPage(ecommerce_driver)

        assert catalog.is_loaded()
        catalog.open_login_from_menu()
        login.login("bod@example.com", "10203040")
        assert catalog.is_loaded()

    def test_02_locked_out_user_shows_error(self, ecommerce_driver):
        catalog = CatalogPage(ecommerce_driver)
        login = LoginPage(ecommerce_driver)

        catalog.open_login_from_menu()
        login.login("alice@example.com", "10203040")
        assert "locked out" in login.get_error_text().lower()

    def test_03_sort_products_by_price_ascending(self, ecommerce_driver):
        catalog = CatalogPage(ecommerce_driver)

        catalog.sort_by_price_ascending()
        assert catalog.get_first_product_price() <= 10.0

    def test_04_add_and_remove_item_from_cart(self, ecommerce_driver):
        catalog = CatalogPage(ecommerce_driver)
        detail = ProductDetailPage(ecommerce_driver)
        cart = CartPage(ecommerce_driver)

        catalog.select_first_product()
        detail.add_to_cart()
        assert catalog.get_cart_count() == 1

        detail.open_cart()
        cart.remove_item()
        assert cart.is_cart_empty()

    def test_05_complete_end_to_end_checkout(self, ecommerce_driver):
        catalog = CatalogPage(ecommerce_driver)
        detail = ProductDetailPage(ecommerce_driver)
        cart = CartPage(ecommerce_driver)
        login = LoginPage(ecommerce_driver)
        checkout = CheckoutPage(ecommerce_driver)

        catalog.select_first_product()
        detail.add_to_cart()
        detail.open_cart()
        cart.proceed_to_checkout()

        login.login("bod@example.com", "10203040")
        checkout.fill_shipping_address(
            name="Refly Tester",
            address="Jl. Raya Sukabumi No. 12",
            city="Sukabumi",
            zip_code="43111",
            country="Indonesia",
        )
        checkout.fill_payment_and_review(
            card_name="Refly Tester",
            card_num="325812657568789",
            exp="03/28",
            cvv="123",
        )
        checkout.place_order()
        assert checkout.is_checkout_complete()

    def test_06_checkout_shipping_form_validation(self, ecommerce_driver):
        catalog = CatalogPage(ecommerce_driver)
        detail = ProductDetailPage(ecommerce_driver)
        cart = CartPage(ecommerce_driver)
        login = LoginPage(ecommerce_driver)
        checkout = CheckoutPage(ecommerce_driver)

        catalog.select_first_product()
        detail.add_to_cart()
        detail.open_cart()
        cart.proceed_to_checkout()

        login.login("bod@example.com", "10203040")
        checkout.submit_empty_shipping()
        assert checkout.has_shipping_validation_errors()

    def test_07_verify_cart_total_calculation(self, ecommerce_driver):
        catalog = CatalogPage(ecommerce_driver)
        detail = ProductDetailPage(ecommerce_driver)
        cart = CartPage(ecommerce_driver)

        catalog.select_first_product()
        detail.add_to_cart()
        detail.open_cart()

        unit_price = cart.get_unit_price()
        cart.increase_quantity()
        expected_total = round(unit_price * 2, 2)
        assert round(cart.get_total_price(), 2) == expected_total

    def test_08_scroll_catalog_and_open_bottom_product(self, ecommerce_driver):
        catalog = CatalogPage(ecommerce_driver)
        detail = ProductDetailPage(ecommerce_driver)

        assert catalog.is_loaded()
        catalog.scroll_down()
        catalog.select_bottom_product()
        detail.add_to_cart()
        assert catalog.get_cart_count() == 1
