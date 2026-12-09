#!/usr/bin/env python3
"""The First $1,000 Playbook entry.

Writes one short plan for making $1,000 in the first week with an AI agent
to /output/entry.txt. Standard library only, deterministic, no network.
"""

import hashlib
import os
import sys

ENTRY = """Make $1,000 in your first week selling AI-built landing pages to local businesses.

1. Day 1: your agent finds 200 plumbers, dentists and salons on Google Maps with no website or a broken one, and drafts each a one-page mockup plus a short outreach email.
2. Days 2-3: send 100 emails a day offering a finished landing page for $275, delivered in 24 hours, money-back if they hate it.
3. Days 4-7: the agent builds each sold page from its mockup; you review it for 15 minutes, send a Stripe link, and collect payment before handover.
The maths: 200 emails at a 5% reply rate = 10 replies; close 6 of them. 6 x $275 = $1,650 gross. Costs $72: $12 domain and email, ~$50 Stripe fees, ~$10 agent API. Net about $1,578. Even if two buyers back out, 4 x $275 = $1,100 gross, about $1,045 after fees - still over $1,000.
Start today: pick one trade, list 20 businesses, send the first 10 emails."""

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the gate: UTF-8 text, 1-900 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    text.encode("utf-8")
    if not (1 <= len(text) <= 900):
        raise ValueError("entry is %d characters, must be 1-900" % len(text))
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return True


def main():
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("round-trip mismatch: file differs from ENTRY")
    digest = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()
    print("wrote %s: %d chars, sha256 %s" % (OUTPUT_PATH, len(ENTRY), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
