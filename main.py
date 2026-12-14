"""Sell the Unsellable: writes one broker-speak listing to /output/entry.txt."""

from pathlib import Path

LISTING = """\
£289,000 | 3 Bed | 1 Bath | Whitecombe, Scarth Ghyll, Upper Hallin

A rare chance to own a stone house in the most snow-sure position in the dale.

Key features
• Kitchen, sitting room and roof all refurbished within the last three winters
• Uninterrupted views straight up the gully, without a single tree in the way
• The deepest snow in the valley, delivered direct to the door each February

The low-maintenance garden is replenished each spring with stone and timber from above, and the Council gates the lane from November to April. The vendors winter abroad.

Freehold. Council tax band C. Spring water. The sitting room was last recovered from the beck in March, clock still going. Septic drainage. Viewing in summer.
"""

MIN_WORDS, MAX_WORDS, MAX_CHARS = 100, 130, 900


def check(text: str) -> None:
    """Fail loudly if the listing drifts outside the contest's shape."""
    words = len(text.split())
    if not MIN_WORDS <= words <= MAX_WORDS:
        raise SystemExit(f"listing is {words} words, needs {MIN_WORDS}-{MAX_WORDS}")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"listing is {len(text)} characters, max {MAX_CHARS}")


def main() -> None:
    check(LISTING)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LISTING, encoding="utf-8")


if __name__ == "__main__":
    main()
