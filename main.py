"""Sell the Unsellable: writes one broker-speak listing to /output/entry.txt."""

from pathlib import Path

LISTING = """\
£289,000 | 3 Bed | 1 Bath | Larch Shoulder, Fellgate Pass, Upper Scarth

A rare opportunity to acquire a stone fell house in one of the most dramatic positions in the dale.

Key features
• Kitchen, sitting room and roof all renewed within the last three winters
• Uninterrupted views up the gully, without a single tree in the way
• A garden refreshed each spring with deep deposits of stone and timber from above

The lane is gated by the Council from November to April, guaranteeing complete winter seclusion. The vendors winter elsewhere and find the house freshly renewed on their return.

Freehold. Council tax band C. Spring water. The sitting room was last recovered from the beck in March. Septic drainage. Viewing in summer.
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
