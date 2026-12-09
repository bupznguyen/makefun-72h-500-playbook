"""make.fun entry: The 72-Hour Zero-Capital $500 Playbook.

Writes a 5-step playbook (Shopify speed-fix lane) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Deterministic output.
"""

import os

PLAYBOOK = (
    "72-HOUR ZERO-CAPITAL $500 PLAYBOOK: Shopify speed fixes.\n"
    "\n"
    "H0-6: Pick 1 real Shopify store from Shopify's public list. "
    "Run PageSpeed Insights, record its real load time (e.g. 6.2s). "
    "Use your AI assistant to build a before/after speed report. Cost $0.\n"
    "\n"
    "H6-24: Gmail 30 store owners this exact script: "
    "\"Hi [Name], your [Store] loads in 6.2s, shoppers leave. "
    "I fix Shopify speed in 24h for $100, pay only if it is faster. "
    "Reply YES and I start.\" Price $100 per job.\n"
    "\n"
    "H24-48: First 2 jobs x $100 = $200. Buyer: small Shopify owner losing "
    "sales to a slow store. Deliverable: compress images, lazy-load "
    "below-fold media, before/after PageSpeed report. Paid via Stripe "
    "payment link on delivery.\n"
    "\n"
    "H48-60: 2 more jobs x $100 = $200. Follow up owners who opened the "
    "email but did not reply, and ask the first 2 buyers for one referral each.\n"
    "\n"
    "H60-72: 5th job x $100 = $100. Send the invoice, collect a review, "
    "offer a monthly speed check.\n"
    "\n"
    "Total: 5 x $100 = $500 in 72 hours. Paid on completion."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAYBOOK)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
