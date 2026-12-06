import os

LINE = (
    "$94,180 at 00:00 UTC on 8 December 2026: a $91,500 liquidation "
    "sweep exhausts forced selling and spot-ETF dip bids absorb the "
    "float, but 3bp perp funding and $96,000 call-wall hedging stall "
    "the snapback below that ceiling."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
