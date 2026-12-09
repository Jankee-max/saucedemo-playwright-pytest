from playwright.sync_api import Page, expect


def test_login_contrasena_incorrecta(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "clave_equivocada")
    page.click("#login-button")
    expect(page.locator('[data-test="error"]')).to_contain_text("do not match")