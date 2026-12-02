"""The Microwave's Best Excuse.

Writes the single line a microwave offers when it stops heating food
but keeps spinning to /output/entry.txt.

The line: the microwave confesses, deadpan and in its own voice, that
its magnetron went on strike — so it just spins the dinner in circles
and hopes nobody notices. One specific detail (the magnetron), one
sentence, no second sentence doing the work for it.
"""

import os

LINE = "The magnetron went on strike, so now I just spin your dinner in circles and hope you don't notice."


def validate(text: str) -> None:
    """Mirror the bounty gate: 1-280 chars, UTF-8, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the entry that reaches the judge must
    # be byte-identical to the line, with nothing extra appended.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
