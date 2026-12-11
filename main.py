"""Sell the Unsellable: writes one broker-speak listing to /output/entry.txt."""

from pathlib import Path

LISTING = """\
$214,000 | 3 Bed | 1 Bath
7 Larkspur Tilt, Lower Wending

Rarely does a home this eager come to market. Brimming with original character on a generous, gently migrating plot, this cottage awaits a buyer who values a property with momentum.

Key Features:
1. Floors with natural flow, pre-graded so every room drains gracefully toward the kitchen.
2. A finished lower level with its own resident hum, a soothing presence day and night.
3. A roof of considerable local renown: widely discussed, rarely encountered, starlit from every bed.

Freshly listed and priced to move. Cash offers welcomed; no survey necessary. Viewings by appointment, calm weather only.

Addendum 14(c), page 9: buyer accepts that the county lists the structure as temporary, and that the hum is not mechanical.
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
