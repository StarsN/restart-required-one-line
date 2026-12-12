#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the one brutally honest restart-popup line (163 of the allowed
199 characters) to entry.txt in $MAKEFUN_OUTPUT_DIR (falling back to
/output), and prints it. Standard library only, no network, deterministic.
"""

import os

LINE = "Restart required to install updates. We waited weeks for the moment that would hurt most: mid-sentence, nothing saved, 37 tabs open. Found it. Restarting in 10:00."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
