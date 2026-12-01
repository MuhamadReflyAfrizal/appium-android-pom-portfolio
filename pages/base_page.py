from pathlib import Path
from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def wait_for_visible(self, locator: tuple[str, str]):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator: tuple[str, str]) -> None:
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type_text(self, locator: tuple[str, str], text: str, clear_first: bool = True) -> None:
        element = self.wait_for_visible(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple[str, str]) -> str:
        return self.wait_for_visible(locator).text

    def is_displayed(self, locator: tuple[str, str]) -> bool:
        try:
            return self.wait_for_visible(locator).is_displayed()
        except Exception:
            return False

    def take_screenshot(self, filename: str) -> Path:
        reports_dir = Path("reports/screenshots")
        reports_dir.mkdir(parents=True, exist_ok=True)
        filepath = reports_dir / filename
        self.driver.save_screenshot(str(filepath))
        return filepath
