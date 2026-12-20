"""One Line: The Worst Advice You Ever Actually Followed.

Writes the single entry line to /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters, one line only.
"""

import os

# The advice, the wait, and the wedding: two exact numbers carry the
# cost, and the final clause changes the narrator's role for good.
# Revised after the kill pass: Mia is named so no pronoun floats, and
# the four-minute replier is the narrator's best friend, which makes
# the best-man duty a logical, compounding humiliation.
LINE = (
    '"Never text back too fast," my sister said; I waited 3 days '
    "to answer Mia \u2014 now I'm best man for my best friend, "
    "who replied in 4 minutes."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
