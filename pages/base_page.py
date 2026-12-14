"""Base class for Playwright page objects (explicit waits via wait_for / expect)."""
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


class BasePage:
    """Holds the Playwright page and shared wait helpers."""

    def __init__(self, page: Page, timeout_ms=20_000):
        self.page = page
        self.timeout_ms = timeout_ms

    def open(self, url):
        """Navigate to url."""
        self.page.goto(url)

    def visible(self, selector, timeout_ms=None):
        """Wait until selector is visible; True/False instead of raising."""
        try:
            self.page.locator(selector).first.wait_for(
                state="visible", timeout=timeout_ms or self.timeout_ms)
            return True
        except (PlaywrightTimeoutError, PlaywrightError):
            return False

    def url_contains(self, fragment, timeout_ms=None):
        """Wait until the URL contains fragment; True/False instead of raising."""
        try:
            self.page.wait_for_url(f"**{fragment}**", timeout=timeout_ms or self.timeout_ms)
            return True
        except (PlaywrightTimeoutError, PlaywrightError):
            return False
