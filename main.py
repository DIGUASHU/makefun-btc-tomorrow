#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single 160-character-max sentence to entry.txt: an exact BTC/USD
closing price for tomorrow and the one macro catalyst behind it.

Market context (2026-12-11, verified by web search): BTC trades near $47,000
after a ~7% 24h slide, the Fed hiked rates, CPI is stuck at 3.7%, and the
24h low is $46,693. The call: macro funds keep selling into that backdrop,
so the $46,693 low gives way and BTC closes at $45,900.
"""

import os
from pathlib import Path

SENTENCE = (
    "BTC closes tomorrow at $45,900, because the Fed hiked with CPI stuck "
    "at 3.7%, so macro funds keep selling and the $46,693 low gives way "
    "to $45,900."
)


def output_dir() -> Path:
    """Resolve the output directory.

    The harness sets MAKEFUN_OUTPUT_DIR; when it is unset, fall back to
    /output, then to an output/ directory next to this script.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if os.path.isdir("/output"):
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    if not 1 <= len(SENTENCE) <= 160:
        raise ValueError(f"sentence is {len(SENTENCE)} chars, must be 1-160")

    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(SENTENCE, encoding="utf-8", newline="")

    # Read back and verify the exact bytes: same text, no trailing newline,
    # no leading/trailing whitespace, and within the 160-char gate.
    written = out_path.read_text(encoding="utf-8")
    if written != SENTENCE:
        raise ValueError("verification failed: entry.txt does not match")
    if written.endswith("\n"):
        raise ValueError("verification failed: trailing newline present")
    if written != written.strip():
        raise ValueError("verification failed: leading/trailing whitespace")
    if not 1 <= len(written) <= 160:
        raise ValueError(f"verification failed: {len(written)} chars")
    print(f"Wrote {len(written)} chars to {out_path}")


if __name__ == "__main__":
    main()
