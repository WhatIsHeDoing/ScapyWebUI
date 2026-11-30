"""Serves the app in-process, so the Playwright tests need no server started by hand."""

import threading
from collections.abc import Iterator

import pytest
from werkzeug.serving import make_server

from app import main


@pytest.fixture(scope="session")
def base_url() -> Iterator[str]:
    """Serves the app on a port the OS picks, and hands its address to Playwright.

    This replaces pytest-base-url's fixture of the same name, which pytest-playwright
    reads, so `page.goto("/")` reaches this server. A fixed port would meet whatever
    already listens there, as macOS's AirPlay Receiver does on 5000.
    """
    server = make_server("127.0.0.1", 0, main.app, threaded=True)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    yield f"http://127.0.0.1:{server.server_port}"

    server.shutdown()
    server.server_close()
    thread.join(timeout=10)


@pytest.fixture(autouse=True)
def empty_cache(monkeypatch: pytest.MonkeyPatch) -> None:
    """Gives each test an empty trace cache, so none reads a result another cached."""
    monkeypatch.setattr(main, "cached_trace_routes", {})
