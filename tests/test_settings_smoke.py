from pages.settings_page import SettingsPage


class TestAndroidSettings:

    def test_09_settings_home_screen_loads(self, driver):
        settings = SettingsPage(driver)
        assert settings.is_settings_loaded(), (
            f"Settings tidak tampil (pkg={driver.current_package}, act={driver.current_activity})"
        )
        menus = settings.get_visible_menu_titles()
        assert len(menus) > 0, "Daftar menu Settings kosong"

    def test_10_scroll_settings_menu_updates_viewport(self, driver):
        settings = SettingsPage(driver)
        assert settings.is_settings_loaded()

        initial_menus = settings.get_visible_menu_titles()
        settings.scroll_down()
        scrolled_menus = settings.get_visible_menu_titles()

        assert len(scrolled_menus) > 0
        assert scrolled_menus != initial_menus, "Viewport tidak bergeser setelah scroll"

    def test_11_open_submenu_and_navigate_back(self, driver):
        settings = SettingsPage(driver)
        assert settings.is_settings_loaded()

        initial_menus = settings.get_visible_menu_titles()
        settings.open_middle_menu_item()
        submenu_texts = settings.get_visible_menu_titles()
        assert submenu_texts != initial_menus, "Halaman tidak berpindah ke sub-menu"

        driver.back()
        assert driver.current_package == "com.android.settings"

    def test_12_scroll_to_bottom_section(self, driver):
        settings = SettingsPage(driver)
        assert settings.is_settings_loaded()

        settings.scroll_down()
        settings.scroll_down()
        bottom_menus = settings.get_visible_menu_titles()
        assert len(bottom_menus) > 0
        assert driver.current_package == "com.android.settings"
