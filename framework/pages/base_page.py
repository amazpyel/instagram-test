"""Base page class implementing common page functionality."""
from typing import Tuple, List
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
from framework.config import config
import allure


class BasePage:
    """
    Base page class following Single Responsibility Principle.
    Provides common methods for all page objects.
    """

    # Cookie popup locators
    REJECT_COOKIES_BUTTON = (By.XPATH, "//div[@role='dialog']//button[contains(text(), 'Decline optional cookies')]")

    def __init__(self, driver: WebDriver):
        """
        Initialize base page.

        Args:
            driver: WebDriver instance.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, config.explicit_wait)

    @allure.step("Navigate to URL: {url}")
    def navigate_to(self, url: str) -> None:
        """
        Navigate to a specific URL.

        Args:
            url: URL to navigate to.
        """
        self.driver.get(url)
        self.handle_cookies_dialog()

    @allure.step("Wait for element to be visible")
    def wait_for_element_visible(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> WebElement:
        """
        Wait for element to be visible.

        Args:
            locator: Tuple of (By, value).
            timeout: Optional custom timeout.

        Returns:
            WebElement when visible.

        Raises:
            TimeoutException: If element not visible within timeout.
        """
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Wait for element to be clickable")
    def wait_for_element_clickable(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> WebElement:
        """
        Wait for element to be clickable.

        Args:
            locator: Tuple of (By, value).
            timeout: Optional custom timeout.

        Returns:
            WebElement when clickable.

        Raises:
            TimeoutException: If element not clickable within timeout.
        """
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Wait for all elements to be present")
    def wait_for_elements_present(
        self, locator: Tuple[str, str], timeout: int = None
    ) -> List[WebElement]:
        """
        Wait for all elements matching locator to be present.

        Args:
            locator: Tuple of (By, value).
            timeout: Optional custom timeout.

        Returns:
            List of WebElements.

        Raises:
            TimeoutException: If elements not present within timeout.
        """
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Click element")
    def click(self, locator: Tuple[str, str]) -> None:
        """
        Click on element after waiting for it to be clickable.

        Args:
            locator: Tuple of (By, value).
        """
        element = self.wait_for_element_clickable(locator)
        element.click()

    @allure.step("Enter text: {text}")
    def enter_text(self, locator: Tuple[str, str], text: str, clear: bool = True) -> None:
        """
        Enter text into element after waiting for it to be visible.

        Args:
            locator: Tuple of (By, value).
            text: Text to enter.
            clear: Whether to clear field before entering text.
        """
        element = self.wait_for_element_visible(locator)
        if clear:
            element.clear()
        element.send_keys(text)

    @allure.step("Get text from element")
    def get_text(self, locator: Tuple[str, str]) -> str:
        """
        Get text from element after waiting for it to be visible.

        Args:
            locator: Tuple of (By, value).

        Returns:
            Element text.
        """
        element = self.wait_for_element_visible(locator)
        return element.text

    @allure.step("Check if element is visible")
    def is_element_visible(self, locator: Tuple[str, str], timeout: int = 5) -> bool:
        """
        Check if element is visible without throwing exception.

        Args:
            locator: Tuple of (By, value).
            timeout: Timeout in seconds.

        Returns:
            True if element is visible, False otherwise.
        """
        try:
            self.wait_for_element_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    @allure.step("Get attribute: {attribute}")
    def get_attribute(self, locator: Tuple[str, str], attribute: str) -> str:
        """
        Get attribute value from element.

        Args:
            locator: Tuple of (By, value).
            attribute: Attribute name.

        Returns:
            Attribute value.
        """
        element = self.wait_for_element_visible(locator)
        return element.get_attribute(attribute)

    @property
    def current_url(self) -> str:
        """Get current page URL."""
        return self.driver.current_url

    @property
    def page_title(self) -> str:
        """Get page title."""
        return self.driver.title

    @allure.step("Handle cookies dialog")
    def handle_cookies_dialog(self) -> None:
        """
        Handle cookies consent dialog if it appears.
        Attempts to decline or allow only essential cookies.
        """
        try:
            # Try to find and click decline button
            if self.is_element_visible(self.REJECT_COOKIES_BUTTON):
                self.click(self.REJECT_COOKIES_BUTTON)
                return
        except (TimeoutException, NoSuchElementException):
            # If cookies dialog is not present or any error occurs, continue
            pass
