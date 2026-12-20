#!/usr/bin/env python3
"""Write the one-sentence backup plan for a total Wi-Fi outage."""

import os
from pathlib import Path

ENTRY = (
    "When the Wi-Fi dies completely, I will hire a carrier pigeon as "
    "head of IT, tie every message to its leg, and blame every delay "
    "on scheduled avian maintenance."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
