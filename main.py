"""Your Session Has Expired entry: one line, written to /output/entry.txt."""

import os
import sys

LINE = (
    "Your session has expired: please log in again, retype the form we "
    "kept, and pretend the last forty minutes were a rehearsal."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
