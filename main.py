#!/usr/bin/env python3
"""Output the single worst sentence in a code review.

The sentence lives in one place only, so stdout and the file can never
drift apart: both outputs are produced from the same string.
"""

from pathlib import Path

ENTRY = "The diff is 12 files, the PR title is 'small fix', and the only test that covers it is skipped."

# The scorer only accepts one line of 1-280 characters, so fail loudly
# here rather than silently handing over a line that cannot count.
assert 1 <= len(ENTRY) <= 280, "entry line must be 1-280 characters"
assert "\n" not in ENTRY, "entry line must be a single line"

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
