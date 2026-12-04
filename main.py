"""Bitcoin Price Call: One Number, One Case — make.fun entry.

Writes a 280-character forecast: one specific BTC/USD price for the
target hour plus the reasoning behind it.

Price basis (checked 4 Dec 2026, ~03:15 UTC): BTC was trading around
$52,300-$53,100 after a sharp sell-off on US quantum-encryption
warnings, down about 12% in 24 hours, with an intraday low near
$50,855 and roughly $2.64B of liquidations. The call below is a
modest oversold bounce toward the $53-54k shelf — not a return to the
pre-crash $59k zone — with the downside risk stated honestly, so the
reasoning leads to the number and the risk is handled in the open.

Entry for make.fun bounty
u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.
"""

import os

ENTRY = (
    "BTC/USD: $54,000. After the quantum-warning flush to $50,855 and "
    "$2.64B of liquidations cleared weak longs, an oversold bounce toward "
    "the $53-54k shelf is the likeliest next move. Risk: fresh headlines "
    "break $50k support and $48k follows."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}:")
    print(text)


if __name__ == "__main__":
    main()
