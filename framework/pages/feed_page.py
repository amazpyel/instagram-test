"""Feed page object for authenticated users."""
from typing import List
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from framework.pages.base_page import BasePage
from framework.config import config
import allure


class FeedPage(BasePage):
    """Page object for Instagram feed page (authenticated users)."""

    # Locators
    # Navigation
    PROFILE_NAV_LINK = (By.XPATH, f"//img[contains(@alt, \"{config.username}'s profile picture\")]")

    # Feed posts
    POSTS = (By.XPATH, "//article[@role='presentation']")
    POST_AUTHOR = (By.XPATH, ".//a[@role='link']//span")
    POST_LIKE_BUTTON = (By.XPATH, ".//button[*[name()='svg'][@aria-label='Like' or @aria-label='Unlike']]")

    @allure.step("Open feed page")
    def open(self) -> "FeedPage":
        """
        Open Instagram feed page.

        Returns:
            Self for method chaining.
        """
        self.navigate_to(config.base_url)
        return self

    @allure.step("Get all posts on feed")
    def get_all_posts(self) -> List[WebElement]:
        """
        Get all post elements currently visible on feed.

        Returns:
            List of post WebElements.
        """
        return self.wait_for_elements_present(self.POSTS)

    @allure.step("Get post by index: {index}")
    def get_post_by_index(self, index: int) -> WebElement:
        """
        Get specific post by index.

        Args:
            index: Post index (0-based).

        Returns:
            Post WebElement.

        Raises:
            IndexError: If index is out of range.
        """
        posts = self.get_all_posts()
        if index < 0 or index >= len(posts):
            raise IndexError(f"Post index {index} out of range (0-{len(posts)-1})")
        return posts[index]

    @allure.step("Like post at index: {post_index}")
    def like_post(self, post_index: int = 0) -> None:
        """
        Like a post by index.

        Args:
            post_index: Index of post to like (default: 0 - first post).
        """
        post = self.get_post_by_index(post_index)
        like_button = post.find_element(*self.POST_LIKE_BUTTON)
        like_button.click()

    @allure.step("Check if post at index {post_index} is liked")
    def is_post_liked(self, post_index: int = 0) -> bool:
        """
        Check if a post is liked.

        Args:
            post_index: Index of post to check (default: 0 - first post).

        Returns:
            True if post is liked, False otherwise.
        """
        post = self.get_post_by_index(post_index)
        like_button = post.find_element(*self.POST_LIKE_BUTTON)
        svg = like_button.find_element(By.XPATH, ".//*[name()='svg']")
        aria_label = svg.get_attribute("aria-label")
        return "Unlike" in aria_label if aria_label else False

    @allure.step("Get post author at index: {post_index}")
    def get_post_author(self, post_index: int = 0) -> str:
        """
        Get author username of a post.

        Args:
            post_index: Index of post (default: 0 - first post).

        Returns:
            Author username.
        """
        post = self.get_post_by_index(post_index)
        author_element = post.find_element(*self.POST_AUTHOR)
        return author_element.text

    @allure.step("Check if feed has posts")
    def has_posts(self) -> bool:
        """
        Check if feed has any posts.

        Returns:
            True if posts are present, False otherwise.
        """
        return len(self.get_all_posts()) > 0

    @allure.step("Get total posts count")
    def get_posts_count(self) -> int:
        """
        Get total number of posts currently visible.

        Returns:
            Number of posts.
        """
        return len(self.get_all_posts())

    @allure.step("Check if user is logged in")
    def is_user_logged_in(self) -> bool:
        """
        Check if user is logged in by verifying navigation elements.

        Returns:
            True if logged in, False otherwise.
        """
        return self.is_element_visible(self.PROFILE_NAV_LINK, timeout=5)
