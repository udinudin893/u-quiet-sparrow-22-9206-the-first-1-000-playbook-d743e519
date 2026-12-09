"""Write the winning First $1,000 Playbook entry to /output/entry.txt.

Stdlib only: os and sys. The entry text is embedded verbatim.
"""

import os
import sys

# Gate: /output/entry.txt must be UTF-8 text of 1-900 characters.
OUTPUT_PATH = os.path.join("/output", "entry.txt")

ENTRY_TEXT = (
    "Day 1: find 50 Shopify stores with no abandoned-cart emails using "
    "BuiltWith's free lookup. Day 2: your agent writes each store a 3-email "
    "rescue sequence (reminder, 10% off, last chance) in Klaviyo's free tier, "
    "drafting the first email from the store's own products. Day 3: email 20 "
    "owners the draft: \"$250 to install your cart emails, invoiced on "
    "install.\" Day 4-5: install for 4 stores, each pays $250 via Stripe link. "
    "Day 6: watch the Klaviyo dashboard and screenshot recovered checkouts. "
    "Day 7: send proof plus a $99/month offer to maintain the flows. "
    "Cost to start: $0. Math: 4 x $250 = $1,000."
)


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
