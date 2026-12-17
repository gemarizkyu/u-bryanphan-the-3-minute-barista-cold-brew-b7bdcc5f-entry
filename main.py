"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one deterministic recipe of at most 180 characters
as UTF-8 text to /output/entry.txt.
"""

import os

LINE = (
    "100g coarse (sea-salt) coffee + 800g cold water (1:8) "
    "in jar; stir 30s, cover, steep 16h room temp. "
    "Paper-strain; never squeeze grounds—that's the "
    "bitterness. Dilute 1:1 over ice."
)


def main() -> None:
    assert 1 <= len(LINE) <= 179
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(
        os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8"
    ) as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
