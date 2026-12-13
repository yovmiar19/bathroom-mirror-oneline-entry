"""Writes one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Reminder: you're loved, you're late, and your shirt is inside out. "
    "In that order of importance."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140, "note must fit the 140-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")


if __name__ == "__main__":
    main()
