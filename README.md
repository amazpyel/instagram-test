# Instagram Test Automation Framework

A robust test automation framework for Instagram using Selenium, Python, Pytest, and Allure reporting. The framework follows SOLID principles and implements the Page Object pattern for maintainability and scalability.

## Features

- **Page Object Pattern**: Clean separation of test logic and page elements
- **SOLID Principles**: Well-structured, maintainable code
- **WebDriverWait**: Reliable element interactions with explicit waits
- **Allure Reporting**: Beautiful, detailed test reports with steps and attachments
- **Poetry**: Modern dependency management
- **Configuration Management**: Environment-based configuration using .env files
- **Browser Support**: Chrome, Firefox, and Edge
- **Resolution Management**: Configurable screen resolutions (FullHD default)
- **Automatic Screenshots**: Captures screenshots on test failures

## Project Structure

```
InstagramTestFramework/
├── framework/
│   ├── config/
│   │   ├── __init__.py
│   │   └── config.py              # Configuration management with resolutions
│   ├── pages/
│   │   ├── __init__.py
│   │   ├── base_page.py           # Base page with common methods & cookies handling
│   │   ├── signup_page.py         # Signup page object
│   │   ├── login_page.py          # Login page object
│   │   ├── home_page_unauthenticated.py  # Home page (unauthenticated)
│   │   └── feed_page.py           # Feed page (authenticated)
│   └── utils/
│       ├── __init__.py
│       └── webdriver_factory.py   # WebDriver factory with resolution support
├── tests/
│   └── test_critical.py            # 5 critical test cases
├── conftest.py                     # Pytest fixtures
├── pyproject.toml                  # Poetry dependencies & pytest config
├── .env.example                    # Example environment configuration
├── .gitignore                      # Git ignore patterns
└── README.md

```

## Prerequisites

- Python 3.10 or higher
- Poetry (for dependency management)
- Chrome/Firefox/Edge browser installed
- ChromeDriver/GeckoDriver/EdgeDriver (managed by Selenium Manager automatically)

## Installation

1. **Clone the repository**:
   ```bash
   cd InstagramTestFramework
   ```

2. **Install Poetry** (if not already installed):
   ```bash
   pip install poetry
   ```

3. **Install dependencies**:
   ```bash
   poetry install
   ```

4. **Set up environment configuration**:
   ```bash
   cp .env.example .env
   ```

5. **Edit `.env` file** with your configuration:
   ```env
   # Browser Settings
   BROWSER=chrome
   HEADLESS=false
   IMPLICIT_WAIT=10
   EXPLICIT_WAIT=15

   # Window Resolution Settings
   RESOLUTION=FULLHD

   # For authenticated tests
   INSTAGRAM_USERNAME=your_username
   INSTAGRAM_PASSWORD=your_password

   BASE_URL=https://www.instagram.com
   ```

## Running Tests

### Run all critical tests:
```bash
poetry run pytest
```

### Run with verbose output:
```bash
poetry run pytest -v
```

### Run specific test categories:

**Unauthenticated tests only**:
```bash
poetry run pytest -m unauthenticated
```

**Authenticated tests only** (requires credentials in .env):
```bash
poetry run pytest -m authenticated
```

**Smoke tests only**:
```bash
poetry run pytest -m smoke
```

### Run specific test:
```bash
poetry run pytest tests/test_critical.py::TestCritical::test_signup_page_elements -v
```

### Run with specific browser:
Set in `.env` file or override:
```bash
BROWSER=firefox poetry run pytest
```

### Run in headless mode:
```bash
HEADLESS=true poetry run pytest
```

### Run with different resolution:
```bash
RESOLUTION=HD poetry run pytest
```

## Resolution Configuration

The framework supports multiple predefined resolutions and custom sizes:

### Predefined Resolutions:
- **FULLHD**: 1920x1080 (default)
- **HD**: 1280x720
- **HD_PLUS**: 1600x900
- **QHD**: 2560x1440
- **4K**: 3840x2160
- **MOBILE**: 375x667
- **TABLET**: 768x1024

### Usage Examples:

**Use FullHD (default)**:
```env
RESOLUTION=FULLHD
```

**Use HD**:
```env
RESOLUTION=HD
```

**Use custom resolution**:
```env
RESOLUTION=CUSTOM
WINDOW_WIDTH=1366
WINDOW_HEIGHT=768
```

**Override via command line**:
```bash
RESOLUTION=4K poetry run pytest
```

## Viewing Allure Reports

1. **Generate and open Allure report**:
   ```bash
   poetry run pytest --alluredir=allure-results
   allure serve allure-results
   ```

2. **Generate static Allure report**:
   ```bash
   allure generate allure-results -o allure-report --clean
   allure open allure-report
   ```

   **Note**: Install Allure command-line tool:
   - **Windows**: `scoop install allure`
   - **macOS**: `brew install allure`
   - **Linux**: Download from [Allure releases](https://github.com/allure-framework/allure2/releases)

## Test Coverage

The framework includes **5 critical test cases** covering essential Instagram functionality:

### TC01: Signup Page Elements ✅
- **Type**: Unauthenticated, Smoke
- **Purpose**: Verify signup page loads with all required fields
- **Validation**: Email, fullname, username, password inputs, signup button, login link

### TC02: Login Page & Navigation ✅
- **Type**: Unauthenticated, Smoke
- **Purpose**: Verify login page loads and navigation to signup works
- **Validation**: Login form elements, navigation flow, URL changes

### TC03: Home Page (Unauthenticated) ✅
- **Type**: Unauthenticated, Smoke
- **Purpose**: Verify home page loads correctly for non-logged users
- **Validation**: Instagram branding, login/signup options availability

### TC04: Invalid Login Validation ✅
- **Type**: Unauthenticated, Smoke
- **Purpose**: Verify login with invalid credentials shows error
- **Validation**: Error message display, error handling

### TC05: Authenticated Feed Interaction ✅
- **Type**: Authenticated, Smoke
- **Purpose**: Verify authenticated user can access feed and interact with posts
- **Validation**: User login status, feed posts presence, like functionality, post author info
- **Prerequisites**: Valid credentials in `.env` file

## Framework Architecture

### SOLID Principles Implementation

1. **Single Responsibility Principle**:
   - Each page object handles only its own page elements and actions
   - Configuration management separated in `config.py`
   - WebDriver creation isolated in `WebDriverFactory`
   - Resolution management in dedicated method `get_window_size()`

2. **Open/Closed Principle**:
   - Base page provides extensible methods
   - Page objects extend base functionality without modifying it
   - New resolutions can be added without changing existing code

3. **Liskov Substitution Principle**:
   - All page objects can be used interchangeably where `BasePage` is expected

4. **Interface Segregation Principle**:
   - Page objects only implement methods relevant to their page
   - No forced implementation of unused methods

5. **Dependency Inversion Principle**:
   - Tests depend on page object abstractions, not concrete implementations
   - Configuration injected via environment variables

### Page Object Pattern

- **BasePage**: Contains common methods (wait, click, enter_text, cookies handling)
- **Page Objects**: Inherit from BasePage and define page-specific locators and methods
- **No Hardcoded Values**: All timeouts, URLs, and resolutions are configurable
- **WebDriverWait**: All element interactions use explicit waits for reliability
- **Automatic Cookies Handling**: Every page navigation automatically handles cookies dialog

### Key Components

#### BasePage
- Common wait methods (visible, clickable, present)
- Element interaction methods (click, enter_text, get_text)
- Attribute and property access
- **Cookies dialog handling** (automatic rejection on page load)

#### Configuration
- Environment variable management
- Browser settings
- Resolution management with predefined options
- Credentials management
- URL management

#### WebDriver Factory
- Browser-specific driver creation
- Headless mode support
- **Resolution configuration** (sets window size based on config)
- Implicit wait setup

## Pytest Configuration

All pytest settings are in `pyproject.toml` under `[tool.pytest.ini_options]`:

- **Test Discovery**: `test_*.py`, `Test*` classes, `test_*` functions
- **Output**: Verbose, short traceback, strict markers
- **Allure**: Automatic results generation and cleanup
- **Markers**: unauthenticated, authenticated, smoke, regression
- **Logging**: Console logging with INFO level and timestamps
- **Test Path**: `tests/`

