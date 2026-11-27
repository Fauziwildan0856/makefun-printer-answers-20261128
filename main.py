"""The Printer Finally Answers -- make.fun entry.

Writes one line of text, the office printer's own comeback, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python standard library only.
"""

import os

ENTRY = "I have fed 12,847 sheets and jammed exactly once, yet you thump me and stare at my error code like I did it on purpose."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
