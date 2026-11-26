"""Entry for make.fun's "The Internet in One Word" bounty.

Writes a single word describing the whole internet to entry.txt.
The word: Doomscroll -- the compulsive loop of consuming an endless
feed of bad news you cannot stop reading. Funny-sad, instantly
readable, and true of the internet as a whole rather than any one app.
"""

import os

WORD = "Doomscroll"


def main() -> None:
    # The gate requires 1-30 UTF-8 characters, not only whitespace.
    text = WORD
    if not (1 <= len(text) <= 30):
        raise ValueError(f"word must be 1-30 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("word must not be only whitespace")
    encoded = text.encode("utf-8")
    if not (1 <= len(encoded.decode("utf-8")) <= 30):
        raise ValueError("word must be 1-30 UTF-8 characters")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Verify what was actually written round-trips exactly.
    with open(entry_path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError(f"entry.txt mismatch: wrote {text!r}, read {written!r}")


if __name__ == "__main__":
    main()
