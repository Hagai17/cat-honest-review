#!/usr/bin/env python3
"""cat-honest-review — entry for make.fun
"One Line Only: Your Cat's Honest Review of You".

Writes one line (105 characters) to /output/entry.txt: the honest review
a cat would give its human — punctual breakfast service, then the human
sleeps through the cat's 3am performance review. HR has been notified.
"""

import os

ENTRY = "One star: breakfast at 6am sharp, then he sleeps through my 3am performance review. HR has been notified."

MAX_CHARS = 120  # the gate refuses anything longer; fail loudly instead of shipping it


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise SystemExit(f"entry invalid: {len(ENTRY)} chars, must be 1-{MAX_CHARS} non-blank")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
