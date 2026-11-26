"""Tests for Port Killer TUI."""

from port_killer.scanner import DEMO_SS, parse_ss_output


def test_parse_ss_output() -> None:
    bindings = parse_ss_output(DEMO_SS)
    assert len(bindings) == 2
    assert bindings[0].port == 3000
    assert bindings[0].pid == 1234
    assert bindings[1].process == "uvicorn"
