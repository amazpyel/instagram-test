import pytest
import allure
from framework.pages import SignupPage, LoginPage, HomePageUnauthenticated, FeedPage
from framework.config import config


@allure.feature("Critical Tests")
@allure.severity(allure.severity_level.CRITICAL)
class TestCritical:
    """Critical test cases for Instagram functionality."""

    @allure.title("TC01: Verify signup page loads with all required fields")
    @allure.story("Unauthenticated - Signup Flow")
    @pytest.mark.smoke
    @pytest.mark.unauthenticated
    def test_signup_page_elements(self, signup_page: SignupPage):
        """
        Test 1: Verify signup page loads correctly with all form elements.

        Steps:
        1. Navigate to signup page
        2. Verify all form fields are present and visible
        3. Verify signup button is present
        4. Verify login link is available
        """
        with allure.step("Open signup page"):
            signup_page.open()

        with allure.step("Verify page title contains 'Sign up' or 'Реєстрація'"):
            assert "Sign up" in signup_page.page_title or "Реєстрація" in signup_page.page_title, \
                "Signup page title is incorrect"

        with allure.step("Verify all form fields are visible"):
            assert signup_page.is_element_visible(signup_page.EMAIL_INPUT), \
                "Email/Phone input field is not visible"
            assert signup_page.is_element_visible(signup_page.FULLNAME_INPUT), \
                "Full name input field is not visible"
            assert signup_page.is_element_visible(signup_page.USERNAME_INPUT), \
                "Username input field is not visible"
            assert signup_page.is_element_visible(signup_page.PASSWORD_INPUT), \
                "Password input field is not visible"

        with allure.step("Verify signup button is visible"):
            assert signup_page.is_element_visible(signup_page.SIGNUP_BUTTON), \
                "Signup button is not visible"

        with allure.step("Verify login link is visible"):
            assert signup_page.is_login_link_visible(), \
                "Login link is not visible on signup page"

    @allure.title("TC02: Verify login page loads and navigation works")
    @allure.story("Unauthenticated - Login Flow")
    @pytest.mark.smoke
    @pytest.mark.unauthenticated
    def test_login_page_and_navigation(self, login_page: LoginPage):
        """
        Test 2: Verify login page loads and navigation to signup works.

        Steps:
        1. Navigate to login page
        2. Verify login form elements are present
        3. Navigate to signup page via link
        4. Verify signup page loads
        """
        with allure.step("Open login page"):
            login_page.open()

        with allure.step("Verify page title contains 'Login' or 'Вхід'"):
            assert "Login" in login_page.page_title or "Вхід" in login_page.page_title, \
                "Login page title is incorrect"

        with allure.step("Verify login form fields are visible"):
            assert login_page.is_element_visible(login_page.USERNAME_INPUT), \
                "Username input field is not visible"
            assert login_page.is_element_visible(login_page.PASSWORD_INPUT), \
                "Password input field is not visible"
            assert login_page.is_element_visible(login_page.LOGIN_BUTTON), \
                "Login button is not visible"

        with allure.step("Verify signup link is visible"):
            assert login_page.is_element_visible(login_page.SIGNUP_LINK), \
                "Signup link is not visible on login page"

        with allure.step("Navigate to signup page"):
            login_page.click_signup_link()

        with allure.step("Verify navigation to signup page successful"):
            assert "/accounts/emailsignup/" in login_page.current_url, \
                f"Expected signup URL, but got: {login_page.current_url}"

    @allure.title("TC03: Verify home page loads for unauthenticated users")
    @allure.story("Unauthenticated - Home Page")
    @pytest.mark.smoke
    @pytest.mark.unauthenticated
    def test_home_page_unauthenticated(self, home_page: HomePageUnauthenticated):
        """
        Test 3: Verify home page loads correctly for unauthenticated users.

        Steps:
        1. Navigate to Instagram home page
        2. Verify Instagram branding is present
        3. Verify login form or login button is available
        4. Verify signup option is available
        """
        with allure.step("Open Instagram home page"):
            home_page.open()

        with allure.step("Verify page title contains 'Instagram'"):
            assert "Instagram" in home_page.page_title, \
                f"Expected 'Instagram' in title, but got: {home_page.page_title}"

        with allure.step("Verify login form or login button is visible"):
            login_form_visible = home_page.is_login_form_visible()
            login_button_visible = home_page.is_element_visible(home_page.LOGIN_BUTTON, timeout=3)
            assert login_form_visible or login_button_visible, \
                "Neither login form nor login button is visible"

        with allure.step("Verify signup option is available"):
            assert home_page.is_element_visible(home_page.SIGNUP_BUTTON, timeout=3), \
                "Signup button/link is not visible on home page"

    @allure.title("TC04: Verify login with invalid credentials shows error")
    @allure.story("Unauthenticated - Login Validation")
    @pytest.mark.smoke
    @pytest.mark.unauthenticated
    def test_invalid_login_shows_error(self, login_page: LoginPage):
        """
        Test 4: Verify login with invalid credentials displays error.

        Steps:
        1. Navigate to login page
        2. Enter invalid credentials
        3. Submit login form
        4. Verify error message is displayed or user remains on login page
        """
        with allure.step("Open login page"):
            login_page.open()

        with allure.step("Enter invalid username"):
            login_page.enter_username("invalid_test_user_999888777")

        with allure.step("Enter invalid password"):
            login_page.enter_password("invalid_password_123456789")

        with allure.step("Submit login form"):
            login_page.click_login()

        with allure.step("Verify error handling (error message or remains on login page)"):
            # Check if error message appears or user stays on login page
            error_message = login_page.get_error_message()
            current_url = login_page.current_url

            # Either error message should be present OR user should remain on login page
            assert len(error_message) > 0 or "/accounts/login/" in current_url, \
                "Expected error message or to remain on login page, but neither occurred"

    @allure.title("TC05: Verify authenticated user can access feed and interact with posts")
    @allure.story("Authenticated - Feed Interaction")
    @pytest.mark.smoke
    @pytest.mark.authenticated
    def test_authenticated_feed_interaction(self, driver):
        """
        Test 5: Verify authenticated user can access feed and interact with posts.

        Prerequisites: Valid Instagram credentials in .env file

        Steps:
        1. Login to Instagram
        2. Navigate to feed
        3. Verify user is logged in
        4. Verify feed has posts
        5. Interact with first post (like)
        """
        # Check if credentials are configured
        if not config.username or not config.password:
            pytest.skip("Instagram credentials not configured in .env file")

        login_page = LoginPage(driver)
        feed_page = FeedPage(driver)

        with allure.step(f"Login with username: {config.username}"):
            login_page.open()
            login_page.login(config.username, config.password)

        with allure.step("Handle post-login prompts"):
            login_page.handle_post_login_prompts()

        with allure.step("Navigate to feed"):
            feed_page.open()

        with allure.step("Verify user is logged in"):
            assert feed_page.is_user_logged_in(), \
                "User is not logged in - profile navigation element not found"

        with allure.step("Verify feed contains posts"):
            assert feed_page.has_posts(), \
                "Feed does not contain any posts"

        with allure.step("Get posts count"):
            posts_count = feed_page.get_posts_count()
            allure.attach(
                str(posts_count),
                name="Posts Count",
                attachment_type=allure.attachment_type.TEXT
            )
            assert posts_count > 0, "Posts count should be greater than 0"

        with allure.step("Get first post author"):
            author = feed_page.get_post_author(0)
            allure.attach(
                author,
                name="First Post Author",
                attachment_type=allure.attachment_type.TEXT
            )
            assert len(author) > 0, "Post author should not be empty"

        with allure.step("Like first post"):
            feed_page.like_post(0)

        with allure.step("Verify post is liked"):
            assert feed_page.is_post_liked(0), \
                "Post was not liked successfully"
