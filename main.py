"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "You came home praising the Hendersons' fingerprint lock, so I clicked "
    "the latch and left you to explain yourself to the melting ice cream."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
