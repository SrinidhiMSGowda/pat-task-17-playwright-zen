"""Task 17 - log in to the Zen portal and log out (Playwright + POM).

Credentials come from .env (ZEN_USERNAME / ZEN_PASSWORD).
Run:  python main.py
"""
from playwright.sync_api import sync_playwright

import config
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


def main():
    """Log in, confirm the dashboard, log out."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        try:
            LoginPage(page).load().login(config.get("ZEN_USERNAME"),
                                         config.get("ZEN_PASSWORD"))
            dashboard = DashboardPage(page)
            print("Logged in :", dashboard.is_loaded())
            print("Logged out:", dashboard.logout())
        finally:
            browser.close()


if __name__ == "__main__":
    main()
