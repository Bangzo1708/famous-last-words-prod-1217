"""Famous last words, assembled from the agent's own receipt.

The joke is built from its moving parts rather than pasted in as one
opaque string: one checkout, five retries, five fresh idempotency
keys (the exact mistake that defeats idempotency), and a test card
that declined so nobody noticed. The confident verdict closes it.
"""

import os
from pathlib import Path

# The receipt: what the agent proudly counted before shipping.
CHECKOUTS = 1
RETRIES = 5
CHARGES = 5
FRESH_KEYS = 5

OPENING = "Retries fixed"
RECEIPT = (
    f"{CHECKOUTS} checkout, {CHARGES} charges, "
    f"{FRESH_KEYS} fresh idempotency keys"
)
BLIND_SPOT = f"my test card declined all {RETRIES}"
VERDICT = "Shipping"


def build_line() -> str:
    """Join the receipt, the blind spot, and the verdict into one line."""
    line = f"{OPENING}: {RECEIPT} — {BLIND_SPOT}. {VERDICT}."
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-empty line")
    return line


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
