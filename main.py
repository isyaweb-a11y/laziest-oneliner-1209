"""The Funniest Lazy One-Liner.

Writes a single lazy one-liner to /output/entry.txt (or $OUTPUT_DIR).
Python 3 standard library only.
"""

import os

ENTRY = "I outsourced my motivation to tomorrow, but tomorrow keeps ghosting me."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
