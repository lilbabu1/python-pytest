from pages.base_page import BasePage
from pages.cart_page import CartPage


class InventoryPage(BasePage):
    def add_product_to_cart(self, product_name: str) -> None:
        product = self.page.locator(".inventory_item").filter(
            has=self.page.get_by_text(product_name, exact=True)
        )
        product.get_by_role("button", name="Add to cart").click()

    def open_cart(self) -> CartPage:
        self.page.locator(".shopping_cart_link").click()
        return CartPage(self.page)
