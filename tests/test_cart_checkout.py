from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_checkout_two_products(page, base_url, sauce_credentials):
    username, password = sauce_credentials
    expected_products = (
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt",
    )

    login_page = LoginPage(page)
    login_page.open(base_url)
    login_page.login(username, password)

    inventory_page = InventoryPage(page)
    for product_name in expected_products:
        inventory_page.add_product_to_cart(product_name)

    cart_page = inventory_page.open_cart()
    assert set(cart_page.product_names()) == set(expected_products)

    checkout_page = cart_page.checkout()
    overview_page = checkout_page.enter_customer_information(
        first_name="Test",
        last_name="User",
        postal_code="12345",
    )
    complete_page = overview_page.finish_order()

    assert complete_page.confirmation_message() == "Thank you for your order!"
