"""Entry for make.fun bounty: The Funniest Lazy One-Liner.

Reads nothing from the input dir (the joke is fixed) and writes the
single-line entry to entry.txt in the output dir.
"""

import os
import sys

ENTRY = (
    "I once spent 4 hours automating a 30-second task so I would "
    "never have to do it again \u2014 it broke on day 2."
)

MAX_CHARS = 200


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            f"Entry is {len(ENTRY)} characters, over the {MAX_CHARS} limit."
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line (no line breaks).")
    if ENTRY != ENTRY.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(f"Input dir: {input_dir}")
    print(f"Wrote {out_path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    sys.exit(main())
