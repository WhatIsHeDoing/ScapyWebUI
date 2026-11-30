# """Scapy UI integration tests."""
import socket

import pytest
from playwright.sync_api import Page, expect

from app import main

# Two hops to example.com, in documentation address ranges (RFC 5737).
EXAMPLE_DOT = 'digraph trace { "198.51.100.1" -> "198.51.100.2" -> "203.0.113.10"; }'
EXAMPLE_ROUTES = [
    ("203.0.113.10", "198.51.100.1:https"),
    ("203.0.113.10", "198.51.100.2:https"),
]


def trace_example_com(domain: str) -> tuple[str, list[tuple[str, str]]]:
    """Stands in for Scapy, answering only for example.com so a wrong domain fails."""
    return {"example.com": (EXAMPLE_DOT, EXAMPLE_ROUTES)}[domain]


def fail_to_resolve(domain: str) -> tuple[str, list[tuple[str, str]]]:
    """Fails as Scapy does for a domain that no DNS server knows."""
    raise socket.gaierror(socket.EAI_NONAME, f"{domain} is not known")


def init(page: Page):
    page.goto("/")
    expect(page).to_have_title("Scapy Web UI")


def test_an_empty_domain_asks_for_a_valid_one(page: Page):
    """The page checks the domain itself, so an empty one never reaches the API."""
    init(page)

    page.get_by_role("button", name="Search").click()

    expect(
        page.get_by_text("Please enter a valid domain name.", exact=True)
    ).to_be_visible()
    page.screenshot(path="screenshots/test_empty_domain.png", full_page=True)


def test_a_domain_the_trace_fails_on_shows_the_oops_message(
    page: Page, monkeypatch: pytest.MonkeyPatch
):
    """The page's check uses the server's own pattern, so only a failed trace gets here.

    A domain that does not resolve is the usual cause, and Scapy raises for it.
    """
    monkeypatch.setattr(main, "trace_with_scapy", fail_to_resolve)
    init(page)

    page.get_by_label("Domain").fill("nothing-here.invalid")
    page.get_by_role("button", name="Search").click()

    expect(
        page.get_by_text("Oops, there was a problem with that domain.", exact=True)
    ).to_be_visible()
    page.screenshot(path="screenshots/test_failed_trace.png", full_page=True)


def test_a_traced_domain_shows_its_routes_and_graph(
    page: Page, monkeypatch: pytest.MonkeyPatch
):
    """A fake trace replaces Scapy's, whose raw sockets need root.

    This covers what the app does with a trace: rendering its graph through graphviz,
    returning it as JSON, and drawing the table and graph in the page.
    """
    monkeypatch.setattr(main, "trace_with_scapy", trace_example_com)
    init(page)
    hop_rows = page.locator("#table tbody tr")
    first_hop_cells = hop_rows.nth(0).get_by_role("cell")
    second_hop_cells = hop_rows.nth(1).get_by_role("cell")
    graph = page.locator("#graph svg")

    page.get_by_label("Domain").fill("example.com")
    page.get_by_role("button", name="Search").click()

    expect(hop_rows).to_have_count(2)
    expect(first_hop_cells).to_have_text(["1", "203.0.113.10", "198.51.100.1:https"])
    expect(second_hop_cells).to_have_text(["2", "203.0.113.10", "198.51.100.2:https"])
    expect(graph).to_contain_text("203.0.113.10")
    page.screenshot(path="screenshots/test_traced_domain.png", full_page=True)
