"""Zen portal dashboard."""
from playwright.sync_api import Page


class DashboardPage:
    """Zen portal dashboard."""

    PROFILE_MENU = ""  # TODO: selector
    LOGOUT_BUTTON = ""  # TODO: selector

    def __init__(self, page: Page):
        self.page = page

    def is_loaded(self):
        """True when visible."""
        raise NotImplementedError

    def logout(self):
        """Log out."""
        raise NotImplementedError
