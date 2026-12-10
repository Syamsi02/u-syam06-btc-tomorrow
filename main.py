"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one exact BTC/USD close call for tomorrow, with the single
catalyst behind it, to /output/entry.txt (the grader's artifact path),
falling back to ./output/entry.txt when run locally.

The call is a fixed, researched line: it was set at build time from the
live market (CoinGecko $49,498 at build time, +4.5% in 24h; press
reports put the morning print above $51,000 with the day's trade near
$50,400, +6.4% in 24h, after $632M of spot-ETF net inflows across
7-8 Dec, the first back-to-back inflow days since late October, with
price pressing the ~$51,700 realized-price level). The program makes
no network call and reads no clock, so repeated runs are byte-identical.
"""

import os

CALL = (
    "Bitcoin closes tomorrow at $52,150 as $632M of two-day spot ETF "
    "inflows carry it through the $51,700 realized-price ceiling."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, "call must be 1-160 characters"
    assert CALL.count(".") == 1, "call must be a single sentence"
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n"
    ) as handle:
        handle.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
