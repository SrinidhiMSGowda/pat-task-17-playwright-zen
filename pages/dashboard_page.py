"""Zen portal header avatar menu (Playwright)."""
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Logged-in portal: avatar menu and Log out."""

    PROFILE_MENU = "div.avatar-main-div"
    LOGOUT_BUTTON = "div.user-avatar-menu:text-is('Log out')"

    def is_loaded(self, timeout_ms=None):
        """True when the avatar menu is visible."""
        return self.visible(self.PROFILE_MENU, timeout_ms)

    def logout(self):
        """Open the avatar menu and click Log out. True when back on /login."""
        try:
            self.page.click(self.PROFILE_MENU)
            self.page.click(self.LOGOUT_BUTTON)
        except (PlaywrightTimeoutError, PlaywrightError) as error:
            print(f"Logout failed: {error.__class__.__name__}")
            return False
        return self.url_contains("/login")
