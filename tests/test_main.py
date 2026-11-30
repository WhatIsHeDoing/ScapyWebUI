# """Scapy UI integration tests."""
from playwright.sync_api import Page, expect


def init(page: Page):
    page.goto("/")
    expect(page).to_have_title("Scapy Web UI")


def test_an_empty_domain_asks_for_a_valid_one(page: Page):
    """The page checks the domain itself, so an empty one never reaches the API."""
    init(page)

    page.get_by_role("button", name="Search").click()

    expect(page.get_by_text("Please enter a valid domain name.")).to_be_visible()
    page.screenshot(path="screenshots/test_empty_domain.png", full_page=True)


def test_valid_domain(page: Page):
    init(page)
    page.get_by_label("Domain").fill("darrenhickling.com")
    page.get_by_role("button", name="Search").click()

    expect(page.locator("#table tbody")).to_be_visible(timeout=30000)
    page.screenshot(path="screenshots/test_valid_domain.png", full_page=True)
