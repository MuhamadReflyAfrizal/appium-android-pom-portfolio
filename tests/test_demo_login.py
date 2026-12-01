from pages.demo_catalog_page import DemoCatalogPage
from pages.demo_login_page import DemoLoginPage


def test_valid_login_redirects_to_catalog(demo_driver):
    catalog = DemoCatalogPage(demo_driver)
    login_page = DemoLoginPage(demo_driver)

    assert catalog.is_catalog_displayed(), "Halaman katalog awal tidak tampil"
    catalog.open_login_screen()
    login_page.login("bob@example.com", "10203040")

    assert catalog.is_catalog_displayed(), "User gagal kembali ke katalog setelah login valid"


def test_locked_out_user_shows_error_message(demo_driver):
    catalog = DemoCatalogPage(demo_driver)
    login_page = DemoLoginPage(demo_driver)

    catalog.open_login_screen()
    login_page.login("alice@example.com", "10203040")

    assert login_page.is_error_displayed(), "Pesan error tidak muncul untuk akun terkunci"
    assert "locked out" in login_page.get_error_text().lower()


def test_add_product_to_cart_updates_badge(demo_driver):
    catalog = DemoCatalogPage(demo_driver)

    assert catalog.is_catalog_displayed(), "Halaman katalog tidak tampil"
    catalog.add_first_product_to_cart()

    assert catalog.is_cart_badge_visible(), "Badge keranjang tidak muncul setelah menambah produk"