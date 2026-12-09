from playwright.sync_api import Page


def test_orden_precio_menor_a_mayor(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    page.select_option('[data-test="product-sort-container"]', "lohi")

    textos = page.locator(".inventory_item_price").all_inner_texts()
    precios = [float(t.replace("$", "")) for t in textos]

    assert precios == sorted(precios)