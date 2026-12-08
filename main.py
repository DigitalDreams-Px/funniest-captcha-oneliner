"""Funniest CAPTCHA One-Liner entry.

Writes a single line -- the funniest thing a CAPTCHA challenge could
say to a human proving they are not a robot -- to entry.txt.
Python standard library only.
"""

# Output: writes the one-liner to entry.txt under MAKEFUN_OUTPUT_DIR (default /output).
# Deterministic: the same single line on every run -- no randomness or time dependence.

import os

LINE = (
    "Congratulations, human. You found the bicycle in nine blurry "
    "squares. The robots are taking notes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
