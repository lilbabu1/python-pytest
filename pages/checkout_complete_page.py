from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    def confirmation_message(self) -> str:
        return self.page.locator(".complete-header").inner_text()
