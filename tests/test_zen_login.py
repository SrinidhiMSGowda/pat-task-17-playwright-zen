"""Task 17 - Zen portal login / logout with Playwright (positive and negative)."""
import pytest
from playwright.sync_api import expect

import config
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage

USERNAME = config.get("ZEN_USERNAME")
PASSWORD = config.get("ZEN_PASSWORD")
needs_credentials = pytest.mark.skipif(
    not (USERNAME and PASSWORD), reason="set ZEN_USERNAME / ZEN_PASSWORD in .env")


@pytest.fixture(name="login_page")
def fixture_login_page(page):
    """Zen login page, loaded."""
    return LoginPage(page).load()


@pytest.mark.login
@needs_credentials
def test_successful_login(login_page):
    """Valid credentials open the dashboard."""
    assert login_page.login(USERNAME, PASSWORD)
    assert DashboardPage(login_page.page).is_loaded()


@pytest.mark.login
def test_unsuccessful_login(login_page):
    """Invalid credentials keep the user on the login page."""
    assert login_page.login("not.a.user@example.com", "wrong-password-123")
    assert not DashboardPage(login_page.page).is_loaded(timeout_ms=8_000)
    assert login_page.is_on_login_page()


def test_username_password_inputs(login_page):
    """Username and password inputs are visible and enabled."""
    for selector in (LoginPage.USERNAME_INPUT, LoginPage.PASSWORD_INPUT):
        expect(login_page.page.locator(selector)).to_be_visible()
        expect(login_page.page.locator(selector)).to_be_enabled()


def test_password_input_is_masked(login_page):
    """The password input hides what is typed."""
    expect(login_page.page.locator(LoginPage.PASSWORD_INPUT)).to_have_attribute(
        "type", "password")


def test_submit_button(login_page):
    """Sign in is visible, enabled and an empty form is not accepted."""
    button = login_page.page.locator(LoginPage.SUBMIT_BUTTON)
    expect(button).to_be_visible()
    expect(button).to_be_enabled()
    button.click()
    assert login_page.is_on_login_page()


@pytest.mark.login
@needs_credentials
def test_logout(login_page):
    """After logging in, Log out returns to the login page."""
    login_page.login(USERNAME, PASSWORD)
    dashboard = DashboardPage(login_page.page)
    assert dashboard.is_loaded()
    assert dashboard.logout()
