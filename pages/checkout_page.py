from pages.base_page import BasePage
from pages.checkout_overview_page import CheckoutOverviewPage


class CheckoutPage(BasePage):
    def enter_customer_information(
        self, first_name: str, last_name: str, postal_code: str
    ) -> CheckoutOverviewPage:
        self.page.get_by_placeholder("First Name").fill(first_name)
        self.page.get_by_placeholder("Last Name").fill(last_name)
        self.page.get_by_placeholder("Zip/Postal Code").fill(postal_code)
        self.page.get_by_role("button", name="Continue").click()
        return CheckoutOverviewPage(self.page)
