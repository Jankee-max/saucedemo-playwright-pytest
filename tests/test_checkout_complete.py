from playwright.sync_api import Page, expect


def test_checkout_completo(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    page.click('[data-test="add-to-cart-sauce-labs-backpack"]')
    page.click(".shopping_cart_link")
    page.click('[data-test="checkout"]')

    page.fill('[data-test="firstName"]', "Sebastian")
    page.fill('[data-test="lastName"]', "Carmona")
    page.fill('[data-test="postalCode"]', "050001")
    page.click('[data-test="continue"]')

    page.click('[data-test="finish"]')
    expect(page.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")