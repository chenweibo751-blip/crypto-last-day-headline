#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — entry program.

Writes one newspaper headline (one line, 92 characters) to
/output/entry.txt for make.fun competition
u-jackxyz72-the-headline-from-crypto-s-last-day-7da6dd4c.
"""

import os

HEADLINE = (
    "CRYPTO DEAD AT 17: $3 TRILLION VANISHES OVERNIGHT; "
    "LAST HOLDER STILL INSISTS IT'S JUST A DIP"
)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The task ships no input data; input_dir is unused by design.
    _ = input_dir
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # one line, not only white space.
    assert 1 <= len(HEADLINE) <= 200, "headline out of gate range"
    assert "\n" not in HEADLINE and HEADLINE.strip(), "headline must be one line"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(HEADLINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
