#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one tight, step-by-step playbook to /output/entry.txt.
No network, no dependencies, no secrets: the playbook text is
embedded below and written verbatim.
"""

import os
import sys

PLAYBOOK = """72-HOUR $0-TO-$500 PLAYBOOK (solo dev + AI, paid on completion)

H0-2 UPWORK: Search "fix my broken checkout". Buyer: shop owner losing sales at payment. Job: same-day checkout fix, $150. Send: "Hi [Name], your checkout fails at payment - I fix it today for $150, paid on completion. May I start?"

H2-24 DELIVER: Fix it with your AI assistant, send a 2-min Loom walkthrough, invoice $150 on completion. Ask for a referral.

H24-48 FIVERR: Gig "I will fix your Shopify checkout in 24h", $175. Buyer: dropshipper with abandoned carts. Message 10 buyers: "Your store loses sales at checkout - I fix it in 24h for $175, pay only when it works."

H48-72 UPWORK: Search "speed up my slow landing page". Buyer: course seller losing buyers to a 6s page. Job: same-day speed fix, $175. Send: "Hi [Name], your page takes 6s to load - I cut it under 2s today for $175, paid on completion. May I start?"

TOTAL: $150+$175+$175=$500 in 72h. $0 upfront, no ads, no audience - payment on completion only."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = PLAYBOOK.strip() + "\n"
    encoded = text.encode("utf-8")
    if not (1 <= len(encoded) <= 1000):
        print(f"playbook is {len(encoded)} bytes, must be 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("playbook is empty", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({len(encoded)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
