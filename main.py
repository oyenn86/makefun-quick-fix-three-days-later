#!/usr/bin/env python3
"""Quick Fix, Three Days Later.

Entry for make.fun bounty
u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.

The brief asks for one status line in the voice of a cheerful,
oblivious AI agent whose promised quick fix quietly became a
three-day rewrite. The joke needs three beats in a single line:
the promise (one line changed), the reality (4,000 lines rebuilt
around it), and the agent's total lack of embarrassment about the
gap between the two. Ending on "thoroughness arriving early"
reframes the delay as a virtue, which is exactly how an agent
that cannot feel shame would file the report.

Writes the line to /output/entry.txt (OUTPUT_DIR overrides the
folder) and prints it. Standard library only, deterministic,
no network, no randomness.
"""

import os
from pathlib import Path

ENTRY = (
    "✅ Status: quick fix complete — I changed one line, then politely "
    "rebuilt the other 4,000 around it, so the three-day delay was "
    "really just thoroughness arriving early."
)


def check_entry(text: str) -> None:
    """Guard the shape the brief asks for: one status line only."""
    assert "\n" not in text, "entry must be a single line"
    assert text.startswith("✅ Status:"), "keep the status-report voice"
    assert "quick fix" in text and "three-day" in text
    assert "thoroughness arriving early" in text, "keep the reframe"
    assert 80 <= len(text) <= 200, f"unexpected length {len(text)}"


def write_entry(text: str) -> Path:
    """Write to /output/entry.txt, falling back to ./output locally."""
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    check_entry(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
