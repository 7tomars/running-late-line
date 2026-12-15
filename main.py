"""One line: the funniest reason you are running late today.

Writes the single entry line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, falling back to /output). Deterministic, stdlib only.
"""

import os

LINE = (
    "Sorry, my neighbor's toddler locked himself in my car with my keys, "
    "my phone, and the confidence of a tiny hostage negotiator, "
    "and he only accepted fruit snacks as ransom."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
