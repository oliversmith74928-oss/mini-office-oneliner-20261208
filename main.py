"""The Office One-Liner Open — make.fun text mini entry.

Writes one original joke about office life to /output/entry.txt
(MAKEFUN_OUTPUT_DIR when set, else ./output). Standard library only.
Deterministic: every run writes the exact same bytes.
"""

import os

JOKE = (
    "Dave from accounts went to grab a coffee at 11am. "
    "The machine is ten steps from his desk. "
    "We've started forwarding his emails to the kitchen."
)


def check(text: str) -> None:
    """Gate: the entry must be 1-280 UTF-8 characters, one line, non-blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) != len(text.strip()):
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} characters, over the 280 limit")


def main() -> None:
    check(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
