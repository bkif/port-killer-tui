"""CLI for Port Killer TUI."""

from __future__ import annotations

import argparse
from rich.console import Console
from rich.table import Table
from port_killer.scanner import DEMO_SS, parse_ss_output


def main() -> int:
    parser = argparse.ArgumentParser(prog="port-killer")
    parser.add_argument("--demo", action="store_true")
    parser.parse_args()
    bindings = parse_ss_output(DEMO_SS)
    table = Table(title="Active Ports")
    table.add_column("Proto")
    table.add_column("Port")
    table.add_column("PID")
    table.add_column("Process")
    for b in bindings:
        table.add_row(b.proto, str(b.port), str(b.pid), b.process)
    Console().print(table)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
