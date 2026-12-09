"""One Star: Where Did the Mud Go — one text for make.fun bounty u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.

Standard library only. Fully deterministic: the same bytes on every run.
Dog priorities (smell) drive the verdict; the star rating is part of the joke and the last clause lands it.
"""

import os
from pathlib import Path

LINE = '★☆☆☆☆ Bath time: entered smelling like adventure, exited smelling like shampoo, and nobody will explain where the mud went.'
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"text is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("text must contain a non-whitespace character")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the text")


if __name__ == "__main__":
    main()
