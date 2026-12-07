import os

# One price call, one sentence: funding, liquidations, ETF flow.

TEXT = (
    "Bitcoin closes 7 December at $47,412 because Binance funding at "
    "-0.9% APR and 58.7m in short liquidations squeeze price above the "
    "6 December high, while 535.7m of Friday ETF outflows cap it under "
    "the intraday high."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
