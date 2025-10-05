"""Configuration management for the test framework."""
import os
from dataclasses import dataclass
from typing import Tuple
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


@dataclass
class Config:
    """Application configuration using environment variables."""

    # Browser settings
    browser: str = os.getenv("BROWSER", "chrome")
    headless: bool = os.getenv("HEADLESS", "false").lower() == "true"
    implicit_wait: int = int(os.getenv("IMPLICIT_WAIT", "10"))
    explicit_wait: int = int(os.getenv("EXPLICIT_WAIT", "15"))

    # Resolution settings
    resolution: str = os.getenv("RESOLUTION", "FULLHD")
    window_width: int = int(os.getenv("WINDOW_WIDTH", "1920"))
    window_height: int = int(os.getenv("WINDOW_HEIGHT", "1080"))

    # Predefined resolutions
    RESOLUTIONS = {
        "FULLHD": (1920, 1080),
        "HD": (1280, 720),
        "HD_PLUS": (1600, 900),
        "QHD": (2560, 1440),
        "4K": (3840, 2160),
        "MOBILE": (375, 667),
        "TABLET": (768, 1024),
        "CUSTOM": None  # Will use WINDOW_WIDTH and WINDOW_HEIGHT
    }

    # Instagram credentials
    username: str = os.getenv("INSTAGRAM_USERNAME", "")
    password: str = os.getenv("INSTAGRAM_PASSWORD", "")

    # URLs
    base_url: str = os.getenv("BASE_URL", "https://www.instagram.com")

    @property
    def signup_url(self) -> str:
        """Get signup page URL."""
        return f"{self.base_url}/accounts/emailsignup/"

    @property
    def login_url(self) -> str:
        """Get login page URL."""
        return f"{self.base_url}/accounts/login/"

    def get_window_size(self) -> Tuple[int, int]:
        """
        Get window size based on resolution setting.

        Returns:
            Tuple of (width, height).
        """
        resolution_key = self.resolution.upper()

        if resolution_key in self.RESOLUTIONS:
            if resolution_key == "CUSTOM":
                return self.window_width, self.window_height
            return self.RESOLUTIONS[resolution_key]

        # Default to FULLHD if invalid resolution
        return self.RESOLUTIONS["FULLHD"]


# Global configuration instance
config = Config()
