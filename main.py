#!/usr/bin/env python3
"""A classified safe place: one dry excuse, checked before it leaves."""

import sys
from pathlib import Path

# The keys are not lost; past me has simply classified their location.
EXCUSE = (
    "Sorry I'm late — I put my keys somewhere safe last night, "
    "and past me is treating the location as classified."
)
GATE_LIMIT = 120


def vet(line: str) -> str:
    """Refuse anything the gate would refuse, before writing a byte."""
    problems = []
    if not line.strip():
        problems.append("blank")
    if "\n" in line or "\r" in line:
        problems.append("more than one line")
    if len(line) > GATE_LIMIT:
        problems.append(f"{len(line)} chars over {GATE_LIMIT}")
    if problems:
        raise SystemExit("gate self-check failed: " + ", ".join(problems))
    return line


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(vet(EXCUSE) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
