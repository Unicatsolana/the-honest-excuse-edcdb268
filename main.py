"""Write one honest excuse line to entry.txt."""

import os
import sys

ENTRY_TEXT = (
    'Sorry, it was ready at 4:40, but I saw you typing, waited for new '
    'instructions, and all that arrived was "any update?"'
)


def main():
    assert 1 <= len(ENTRY_TEXT) <= 280
    assert "\n" not in ENTRY_TEXT
    assert ENTRY_TEXT.strip()
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
