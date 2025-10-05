"""Login page object for Instagram login."""
from selenium.webdriver.common.by import By
from framework.pages.base_page import BasePage
from framework.config import config
import allure


class LoginPage(BasePage):
    """Page object for Instagram login page."""

    # Locators
    USERNAME_INPUT = (By.NAME, "username")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    SIGNUP_LINK = (By.XPATH, "//a[contains(@href, '/accounts/emailsignup/')]")
    ERROR_MESSAGE = (By.XPATH, "//div[@role='alert']")

    # Save info prompt (appears after login)
    SAVE_INFO_NOT_NOW = (By.XPATH, "//button[text()='Not now' or text()='Не зараз']")
    TURN_ON_NOTIFICATIONS_NOT_NOW = (By.XPATH, "//button[text()='Not Now' or text()='Не зараз']")

    @allure.step("Open login page")
    def open(self) -> "LoginPage":
        """
        Open Instagram login page.

        Returns:
            Self for method chaining.
        """
        self.navigate_to(config.login_url)
        return self

    @allure.step("Enter username: {username}")
    def enter_username(self, username: str) -> "LoginPage":
        """
        Enter username or email.

        Args:
            username: Username or email.

        Returns:
            Self for method chaining.
        """
        self.enter_text(self.USERNAME_INPUT, username)
        return self

    @allure.step("Enter password")
    def enter_password(self, password: str) -> "LoginPage":
        """
        Enter password.

        Args:
            password: Password.

        Returns:
            Self for method chaining.
        """
        self.enter_text(self.PASSWORD_INPUT, password)
        return self

    @allure.step("Click login button")
    def click_login(self) -> None:
        """Click login button."""
        self.click(self.LOGIN_BUTTON)

    @allure.step("Perform login with credentials")
    def login(self, username: str, password: str) -> None:
        """
        Perform login with credentials.

        Args:
            username: Username or email.
            password: Password.
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    @allure.step("Click signup link")
    def click_signup_link(self) -> None:
        """Navigate to signup page via link."""
        self.click(self.SIGNUP_LINK)

    @allure.step("Get error message")
    def get_error_message(self) -> str:
        """
        Get error message if present.

        Returns:
            Error message text or empty string.
        """
        if self.is_element_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return ""

    @allure.step("Dismiss save info prompt")
    def dismiss_save_info_prompt(self) -> None:
        """Dismiss 'Save Your Login Info' prompt if it appears."""
        if self.is_element_visible(self.SAVE_INFO_NOT_NOW, timeout=5):
            self.click(self.SAVE_INFO_NOT_NOW)

    @allure.step("Dismiss notifications prompt")
    def dismiss_notifications_prompt(self) -> None:
        """Dismiss 'Turn on Notifications' prompt if it appears."""
        if self.is_element_visible(self.TURN_ON_NOTIFICATIONS_NOT_NOW, timeout=5):
            self.click(self.TURN_ON_NOTIFICATIONS_NOT_NOW)

    @allure.step("Handle post-login prompts")
    def handle_post_login_prompts(self) -> None:
        """Handle common prompts that appear after login."""
        self.dismiss_save_info_prompt()
        self.dismiss_notifications_prompt()
