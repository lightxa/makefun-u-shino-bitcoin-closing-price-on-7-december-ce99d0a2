"""Bitcoin Closing Price on 7 December (make.fun).

Writes one short text to /output/entry.txt: exactly one Bitcoin price
in USD for the Binance BTC/USDT daily close on 7 December 2026, plus
one sentence of concrete reasoning naming the level behind that number.

The call is deliberate, not a round guess: $44,120 sits between the
defended 5 December low ($40,833, tested and held into the close) and
the 4 December close ($45,500), i.e. a bounce off the defended low
that stalls short of the prior close. Pure stdlib, deterministic,
no network at runtime.
"""

ENTRY_TEXT = (
    "$44,120. The $40,833 low held into the 5 December close, so dip "
    "buyers defending that level lift BTC toward the $45,500 prior "
    "close without clearing it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the entry text and check it against the kit gate."""
    text = ENTRY_TEXT
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-240")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(encoded)} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
