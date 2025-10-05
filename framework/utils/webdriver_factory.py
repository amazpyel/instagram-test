"""WebDriver factory for creating browser instances."""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from framework.config import config


class WebDriverFactory:
    """Factory for creating WebDriver instances following Factory pattern."""

    @staticmethod
    def create_driver(browser: str = None, headless: bool = None) -> webdriver.Remote:
        """
        Create a WebDriver instance based on browser type.

        Args:
            browser: Browser name (chrome, firefox, edge). Uses config if None.
            headless: Run browser in headless mode. Uses config if None.

        Returns:
            WebDriver instance.

        Raises:
            ValueError: If browser type is not supported.
        """
        browser = browser or config.browser
        headless = headless if headless is not None else config.headless

        browser = browser.lower()

        if browser == "chrome":
            return WebDriverFactory._create_chrome(headless)
        elif browser == "firefox":
            return WebDriverFactory._create_firefox(headless)
        elif browser == "edge":
            return WebDriverFactory._create_edge(headless)
        else:
            raise ValueError(f"Unsupported browser: {browser}")

    @staticmethod
    def _create_chrome(headless: bool) -> webdriver.Chrome:
        """Create Chrome WebDriver instance."""
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(config.implicit_wait)

        # Set window size based on configuration
        width, height = config.get_window_size()
        driver.set_window_size(width, height)

        return driver

    @staticmethod
    def _create_firefox(headless: bool) -> webdriver.Firefox:
        """Create Firefox WebDriver instance."""
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")

        driver = webdriver.Firefox(options=options)
        driver.implicitly_wait(config.implicit_wait)

        # Set window size based on configuration
        width, height = config.get_window_size()
        driver.set_window_size(width, height)

        return driver

    @staticmethod
    def _create_edge(headless: bool) -> webdriver.Edge:
        """Create Edge WebDriver instance."""
        options = EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        driver = webdriver.Edge(options=options)
        driver.implicitly_wait(config.implicit_wait)

        # Set window size based on configuration
        width, height = config.get_window_size()
        driver.set_window_size(width, height)

        return driver
