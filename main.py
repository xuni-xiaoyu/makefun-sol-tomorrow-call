import os

LINE = (
    "SOL closes tomorrow, Dec 11, at $142.50: ETF-inflow headlines pull "
    "spot bids through the $140 wall while shorts cover into thin books."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
