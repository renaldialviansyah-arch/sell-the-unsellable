"""Sell the Unsellable: writes one broker-speak listing to /output/entry.txt."""

from pathlib import Path

LISTING = """\
$189,900 | 3 Bed | 1.5 Bath
14 Marrow Hollow Lane, Gristle Fen

Priced to sell! Charm, character and untapped potential converge in this one-of-a-kind cottage, waiting for a buyer with vision and a sense of adventure.

Key features:
1. Gently flowing floors that guide you naturally from the front door to the garden.
2. A full lower level with its own steady, soothing hum, cool in every season.
3. Skylights throughout, inviting natural light, fresh air and seasonal rainfall straight into the upper rooms.

Lovingly maintained by nature and tucked well away from neighbours, this rare find rewards imagination. Sold strictly as-is; cash buyers preferred. Showings by appointment, weather permitting; the previous owners are happy to answer questions through the basement door. Motivated seller.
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
