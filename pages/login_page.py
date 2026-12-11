"""Zen portal login page."""
from playwright.sync_api import Page


class LoginPage:
    """Zen portal login page."""

    USERNAME_INPUT = ""  # TODO: selector
    PASSWORD_INPUT = ""  # TODO: selector
    SUBMIT_BUTTON = ""  # TODO: selector
    ERROR_MESSAGE = ""  # TODO: selector

    def __init__(self, page: Page):
        self.page = page

    def open(self, url):
        """Go to the login page."""
        raise NotImplementedError

    def login(self, username, password):
        """Fill and submit."""
        raise NotImplementedError
