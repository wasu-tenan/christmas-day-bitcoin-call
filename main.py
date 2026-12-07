"""Write the competition entry: a tight Bitcoin outlook with a Christmas Day
price call, to /output/entry.txt.

The entry is a short English analysis written for 7 December 2026: where
Bitcoin stands after the 4 December crash to $42,000, the three drivers
that matter into Christmas (spot ETF flows, the 9 December Fed decision,
exchange supply), and one headline price call with a range and a stated
confidence. This program only writes that fixed text out, with no trailing
newline. It is deterministic: no network, no clock, no randomness.
"""

import argparse
import os

SENTENCES = (
    "Bitcoin is $48,000 on 7 December, up 9% in a day after a $42,000 low on 4 December.",
    "Still down 20% on the week, 37% on the month: a short squeeze, not a turn.",
    "$498m liquidated in 24 hours, 60% shorts, after $3.65bn flushed 4-6 December.",
    "Three drivers decide Christmas.",
    "ETF flows: a record $6.2bn left US spot ETFs in November and $1.25bn on 3-4 December, though ~40% is basis-trade unwinds per Glassnode, not directional selling.",
    "The Fed: a 25bp hike on 9 December is 96% priced, so guidance moves markets, with the 10-year above 5%.",
    "Supply: 19,900 BTC hit exchanges on 1 December, a top-5% day.",
    "Call: $52,000 on Christmas Day, the $52,071 seven-day midpoint, range $44,000-$58,000, 55% confidence.",
    "Wrong on a daily close below $42,000, or ETF outflows above $1bn the week after the Fed.",
)

ENTRY = " ".join(SENTENCES)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write the Christmas Day Bitcoin call entry.")
    parser.add_argument("--output", default=None,
                        help="Output directory (or entry.txt file path).")
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if out_dir.endswith(".txt"):
        path = out_dir
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
