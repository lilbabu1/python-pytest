from playwright.sync_api import Page, expect


def test_verify_pwlocators(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    expect(page.get_by_title("Home page link")).to_have_text("Home")
    expect(page.get_by_title("HyperText Markup Language")).to_have_text("HTML")

    page.wait_for_timeout(3000)
