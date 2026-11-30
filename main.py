"""food-combo-one-liner: one line defending a weird food combo.

The entry line is stored in TEXT and written verbatim to
/output/entry.txt so the bounty grader can read it as a plain
UTF-8 text file. Standard library only, no arguments needed.
"""

import os

TEXT = (
    "Pickles on peanut butter toast: the brine slices through "
    "the sticky sweet like a heckler with perfect timing."
)


def main() -> None:
    """Write the entry line to /output/entry.txt with mode 0644."""
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
