from pages.settings_page import SettingsPage


def test_settings_home_screen_loads(driver):
    settings = SettingsPage(driver)
    assert settings.is_settings_loaded(), f"Settings tidak tampil (pkg={driver.current_package}, act={driver.current_activity})"

    menus = settings.get_visible_menu_titles()
    assert len(menus) > 0, "Daftar menu Settings kosong"
