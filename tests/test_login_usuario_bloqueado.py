from playwright.sync_api import Page, expect


def test_login_usuario_bloqueado(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "locked_out_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")
    expect(page.locator('[data-test="error"]')).to_contain_text("locked out")