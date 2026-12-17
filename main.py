"""Emit the pillow-alibi one-liner for the make.fun bounty.

The joke lives in ENTRY below; running the script writes it verbatim
to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output) for the gate.
"""

import os
from pathlib import Path

ENTRY = "Your Honor, I never held him down — he kept pressing snooze and calling it 'five more minutes with my emotional support rectangle.'"


def main() -> None:
    """Write the one-line entry to entry.txt in the output folder."""
    assert len(ENTRY) < 160, f"entry must stay under 160 chars, got {len(ENTRY)}"
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    assert destination.read_text(encoding="utf-8") == ENTRY
    print(f"wrote {destination} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
