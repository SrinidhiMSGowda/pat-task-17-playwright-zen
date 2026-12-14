"""Zen portal login page (Playwright)."""
from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for https://v2.zenclass.in/login."""

    URL = "https://v2.zenclass.in/login"
    USERNAME_INPUT = "input[placeholder='Enter your mail']"
    PASSWORD_INPUT = "input[type='password']"
    SUBMIT_BUTTON = "button[type='submit']:has-text('Sign in')"

    def load(self):
        """Open the login page and wait for the form."""
        self.open(self.URL)
        self.page.locator(self.USERNAME_INPUT).wait_for(state="visible")
        return self

    def login(self, username, password):
        """Fill in the credentials and submit. Returns False on a Playwright error."""
        try:
            self.page.fill(self.USERNAME_INPUT, username)
            self.page.fill(self.PASSWORD_INPUT, password)
            self.page.click(self.SUBMIT_BUTTON)
            return True
        except (PlaywrightTimeoutError, PlaywrightError) as error:
            print(f"Login form could not be used: {error.__class__.__name__}")
            return False

    def is_on_login_page(self):
        """True while the browser is still on /login."""
        return "/login" in self.page.url
