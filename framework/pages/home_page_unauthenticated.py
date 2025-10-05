"""Home page object for unauthenticated users."""
from selenium.webdriver.common.by import By
from framework.pages.base_page import BasePage
from framework.config import config
import allure


class HomePageUnauthenticated(BasePage):
    """Page object for Instagram home page (unauthenticated)."""

    # Locators
    LOGIN_BUTTON = (By.XPATH, "//a[@role='link' and contains(@href, '/accounts/login/')]")
    SIGNUP_BUTTON = (By.XPATH, "//a[contains(@href, '/accounts/emailsignup/')]")

    # Login form on home page
    USERNAME_INPUT = (By.NAME, "username")

    @allure.step("Open home page (unauthenticated)")
    def open(self) -> "HomePageUnauthenticated":
        """
        Open Instagram home page.

        Returns:
            Self for method chaining.
        """
        self.navigate_to(config.base_url)
        return self

    @allure.step("Check if login form is visible")
    def is_login_form_visible(self) -> bool:
        """
        Check if login form is visible on home page.

        Returns:
            True if visible, False otherwise.
        """
        return self.is_element_visible(self.USERNAME_INPUT)
