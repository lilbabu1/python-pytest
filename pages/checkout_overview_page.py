from pages.base_page import BasePage
from pages.checkout_complete_page import CheckoutCompletePage


class CheckoutOverviewPage(BasePage):
    def finish_order(self) -> CheckoutCompletePage:
        self.page.get_by_role("button", name="Finish").click()
        return CheckoutCompletePage(self.page)
