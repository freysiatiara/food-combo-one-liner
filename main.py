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
    # Validation guard: read the file back and verify the entry text
    # survived the round-trip verbatim and meets the bounty gate
    # (1-199 characters, not whitespace-only).
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    entry = written.rstrip("\n")
    if entry != TEXT:
        raise SystemExit("entry.txt content does not match TEXT")
    if not 1 <= len(entry) <= 199:
        raise SystemExit(
            f"entry.txt length {len(entry)} is outside the 1-199 character gate"
        )
    if not entry.strip():
        raise SystemExit("entry.txt is whitespace-only")


if __name__ == "__main__":
    main()
