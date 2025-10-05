"""Signup page object for Instagram email signup."""
from selenium.webdriver.common.by import By
from framework.pages.base_page import BasePage
from framework.config import config
import allure


class SignupPage(BasePage):
    """Page object for Instagram email signup page."""

    # Locators
    EMAIL_INPUT = (By.NAME, "emailOrPhone")
    FULLNAME_INPUT = (By.NAME, "fullName")
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    SIGNUP_BUTTON = (By.XPATH, "//button[@type='submit']")
    LOGIN_LINK = (By.XPATH, "//a[contains(@href, '/accounts/login/')]")

    @allure.step("Open signup page")
    def open(self) -> "SignupPage":
        """
        Open Instagram signup page.

        Returns:
            Self for method chaining.
        """
        self.navigate_to(config.signup_url)
        return self

    @allure.step("Check if login link is visible")
    def is_login_link_visible(self) -> bool:
        """
        Check if login link is visible.

        Returns:
            True if visible, False otherwise.
        """
        return self.is_element_visible(self.LOGIN_LINK)
