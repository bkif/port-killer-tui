"""Port scanner parser."""

from __future__ import annotations

from dataclasses import dataclass
import re
from typing import List


@dataclass(frozen=True)
class PortBinding:
    proto: str
    port: int
    pid: int
    process: str


DEMO_SS = """tcp   LISTEN 0 128 0.0.0.0:3000 0.0.0.0:* users:(("node",pid=1234,fd=12))
tcp   LISTEN 0 128 127.0.0.1:8000 0.0.0.0:* users:(("uvicorn",pid=5678,fd=8))
"""


def parse_ss_output(raw: str) -> List[PortBinding]:
    bindings: List[PortBinding] = []
    for line in raw.splitlines():
        m = re.search(r"^(tcp|udp)\s+.*?:(\d+)\s+.*?\"([^\"]+)\",pid=(\d+)", line.strip())
        if m:
            bindings.append(
                PortBinding(
                    proto=m.group(1),
                    port=int(m.group(2)),
                    process=m.group(3),
                    pid=int(m.group(4)),
                )
            )
    return bindings
