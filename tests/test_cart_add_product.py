from playwright.sync_api import Page, expect


def test_carrito_agregar_producto(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    contador = page.locator(".shopping_cart_badge")
    expect(contador).to_be_hidden()

    page.click('[data-test="add-to-cart-sauce-labs-backpack"]')

    expect(contador).to_have_text("1")