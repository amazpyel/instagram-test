"""Pytest configuration and fixtures."""
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from framework.utils import WebDriverFactory
from framework.pages import (
    SignupPage,
    LoginPage,
    HomePageUnauthenticated,
    FeedPage,
)
import allure


@pytest.fixture(scope="function")
def driver() -> WebDriver:
    """
    Create WebDriver instance for each test.

    Yields:
        WebDriver instance.
    """
    driver = WebDriverFactory.create_driver()
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def signup_page(driver: WebDriver) -> SignupPage:
    """
    Create SignupPage instance.

    Args:
        driver: WebDriver fixture.

    Returns:
        SignupPage instance.
    """
    return SignupPage(driver)


@pytest.fixture(scope="function")
def login_page(driver: WebDriver) -> LoginPage:
    """
    Create LoginPage instance.

    Args:
        driver: WebDriver fixture.

    Returns:
        LoginPage instance.
    """
    return LoginPage(driver)


@pytest.fixture(scope="function")
def home_page(driver: WebDriver) -> HomePageUnauthenticated:
    """
    Create HomePageUnauthenticated instance.

    Args:
        driver: WebDriver fixture.

    Returns:
        HomePageUnauthenticated instance.
    """
    return HomePageUnauthenticated(driver)


@pytest.fixture(scope="function")
def feed_page(driver: WebDriver) -> FeedPage:
    """
    Create FeedPage instance.

    Args:
        driver: WebDriver fixture.

    Returns:
        FeedPage instance.
    """
    return FeedPage(driver)


@pytest.fixture(scope="function")
def authenticated_driver(driver: WebDriver) -> WebDriver:
    """
    Create authenticated WebDriver instance.

    Note: This fixture requires INSTAGRAM_USERNAME and INSTAGRAM_PASSWORD
    to be set in .env file.

    Args:
        driver: WebDriver fixture.

    Yields:
        Authenticated WebDriver instance.
    """
    from framework.config import config

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(config.username, config.password)
    login_page.handle_post_login_prompts()

    yield driver


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest hook to capture test results and attach screenshots on failure.

    Args:
        item: Test item.
        call: Test call info.
    """
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        # Get driver from fixture if available
        if "driver" in item.fixturenames:
            driver = item.funcargs["driver"]
            allure.attach(
                driver.get_screenshot_as_png(),
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
