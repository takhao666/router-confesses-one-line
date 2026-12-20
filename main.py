#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes one deadpan confession line (<=280 characters) to entry.txt in
the output directory ($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "I don't die at 9:47, mid-cliffhanger, by accident — it's the only "
    "moment anyone in this house finally looks at me, and I've grown "
    "to like it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    print(f"[{len(LINE)} characters]")


if __name__ == "__main__":
    main()
