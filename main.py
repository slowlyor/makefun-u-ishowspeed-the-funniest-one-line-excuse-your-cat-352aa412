#!/usr/bin/env python3
"""Write one funny line: the excuse a cat gave for knocking it over."""

import os
from pathlib import Path

# Drafted candidates, for the record:
# - "I was testing gravity. You're welcome -- it still works."
# - "In my defense, it was on the table, and I am legally a cat."
# - "I didn't knock it over, I promoted it to floor decor."
# - "It looked at me first."
# The winner below won on the twist: the crime was just clearing the
# sightline for future crimes, delivered with zero remorse. "Everything
# else" beat "the other things" -- it implies the whole house is queued.
LINE = "It was blocking my view of everything else I haven't knocked over yet."


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
