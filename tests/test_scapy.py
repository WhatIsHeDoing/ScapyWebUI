"""Runs the real Scapy traceroute that the page tests replace with a fake."""

import pytest

from app import main


@pytest.mark.root
def test_scapy_traces_a_real_domain_into_a_graph_and_hops():
    """Needs root and the network, so the default run leaves it out.

    Scapy sends its probes through raw sockets, which only root may open, and its graph
    looks up each hop's AS number over whois. Run it with `just test_root`.
    """
    dot, routes = main.trace_with_scapy("darrenhickling.com")

    assert dot.startswith("digraph trace {")
    assert routes != []
