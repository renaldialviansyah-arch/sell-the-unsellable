"""Sell the Unsellable: writes one broker-speak listing to /output/entry.txt."""

from pathlib import Path

LISTING = """\
$189,900 | 3 Bed | 1.5 Bath
14 Marrow Hollow Lane, Gristle Fen

Charm, character and potential converge in this one-of-a-kind cottage, ready for a buyer with vision.

Key features:
1. Gently flowing floors that guide you naturally from the front door to the garden.
2. A full lower level with its own steady, soothing hum, cool in every season.
3. Skylights throughout, inviting natural light, fresh air and seasonal rainfall straight into the upper rooms.

Lovingly maintained by nature and tucked well away from neighbours, this rare find rewards imagination. Offered as-is. Showings by appointment, weather permitting; the previous owners are happy to answer questions through the basement door. Motivated seller.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LISTING, encoding="utf-8")


if __name__ == "__main__":
    main()
