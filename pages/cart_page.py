from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    def product_names(self) -> list[str]:
        return self.page.locator(".cart_item .inventory_item_name").all_text_contents()

    def checkout(self) -> CheckoutPage:
        self.page.get_by_role("button", name="Checkout").click()
        return CheckoutPage(self.page)
