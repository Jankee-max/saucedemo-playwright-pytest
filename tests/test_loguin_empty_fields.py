from playwright.sync_api import Page, expect


def test_login_campos_vacios(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.click("#login-button")
    expect(page.locator('[data-test="error"]')).to_contain_text("Username is required")