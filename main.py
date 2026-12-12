#!/usr/bin/env python3
"""Write the honest 'Restart Required to Install Updates' popup line.

The joke is built from the three things that make the real popup sting:
it arrives mid-sentence, it does not care how much unsaved work is open,
and the update itself is almost never worth the interruption. The second
button is the honest version of "Remind me later".
"""
import os

ENTRY = (
    "Restart required to install updates: yes, now \u2014 mid-sentence, "
    "63 unsaved tabs open, meeting in 4 minutes \u2014 all to move one icon. "
    "[Restart now] [Remind me during the meeting]"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the directory
    # itself: the grader owns /output and removing it can fail.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
