#!/usr/bin/env python3
"""Write one funny, realistic 2030 prediction to /output/entry.txt."""

import os

LINE = (
    "In 2030, Grandma will video-call her fridge to ask why it ordered "
    "oat milk again — and the fridge will blame Grandpa, who was napping."
)


def main() -> None:
    # Gate guard: exactly one line, 1-160 characters, never blank.
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, cap is 160"
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
